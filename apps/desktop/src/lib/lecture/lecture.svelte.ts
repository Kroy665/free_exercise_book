// Lecture player: plays a topic's teacher script step by step, tells the notes which part
// to highlight, and pauses at questions. Steps use the audio made ahead of time for the
// topic (downloaded when it opens); steps without it are spoken by the built-in Kokoro voice.
import { api, assistantApi, type Lecture } from "$lib/api";
import { chunks } from "$lib/tts/speech";
import { settings } from "$lib/stores/settings.svelte";
import { onSpeak, stop as stopTts, synth, voiceReady } from "$lib/tts/tts.svelte";

export type LecturePhase = "idle" | "preparing" | "playing" | "paused" | "question" | "answer" | "done";

export const lecture = $state({
  topicId: "",
  data: null as Lecture | null,
  index: 0,
  phase: "idle" as LecturePhase,
  /** Set when the student has answered the step's question (its spoken answer follows). */
  answered: false,
  error: "",
  /** Background preparation of the whole lecture's audio: chunks done / all chunks. */
  prepared: 0,
  toPrepare: 0,
});

let run = 0;
// Kokoro makes lecture audio at its normal speed; the speed setting is applied on playback,
// to ready-made clips and Kokoro alike, so a change takes effect at once and the audio
// already made stays usable.
const KOKORO_SPEED = 1;
// Jumping to another step drops synthesis queued for the old one.
let gen = 0;
function queued(text: string): Promise<Float32Array> {
  const mine = gen;
  return synth(text, { live: () => mine === gen, speed: KOKORO_SPEED });
}
// The piece of audio playing now (or loaded and waiting while paused), and how to end the
// wait for it when the lecture is stopped or moved.
let current: HTMLAudioElement | null = null;
let release: (() => void) | null = null;

/** Playback speed from the settings (the same one the Kokoro voice uses elsewhere). */
function rate(): number {
  const n = Number(settings.tts_speed);
  return Number.isFinite(n) && n >= 0.5 && n <= 2 ? n : 1;
}

/** Apply a changed speed to the audio that is playing now. */
export function applySpeed() {
  if (current) current.playbackRate = rate();
}

/** 24 kHz mono samples as a 16-bit WAV file. */
function wav(samples: Float32Array): Blob {
  const n = samples.length;
  const view = new DataView(new ArrayBuffer(44 + n * 2));
  const text = (at: number, s: string) => { for (let i = 0; i < s.length; i++) view.setUint8(at + i, s.charCodeAt(i)); };
  text(0, "RIFF"); view.setUint32(4, 36 + n * 2, true); text(8, "WAVE");
  text(12, "fmt "); view.setUint32(16, 16, true); view.setUint16(20, 1, true); view.setUint16(22, 1, true);
  view.setUint32(24, 24_000, true); view.setUint32(28, 48_000, true); view.setUint16(32, 2, true); view.setUint16(34, 16, true);
  text(36, "data"); view.setUint32(40, n * 2, true);
  for (let i = 0; i < n; i++) view.setInt16(44 + i * 2, Math.max(-1, Math.min(1, samples[i])) * 0x7fff, true);
  return new Blob([view.buffer], { type: "audio/wav" });
}

/** Play samples to the end at the set speed, pitch unchanged (resolves early on halt()). */
async function play(samples: Float32Array): Promise<void> {
  const url = URL.createObjectURL(wav(samples));
  const el = new Audio(url);
  el.preservesPitch = true;
  (el as HTMLAudioElement & { webkitPreservesPitch?: boolean }).webkitPreservesPitch = true;
  el.playbackRate = rate();
  current = el;
  try {
    await new Promise<void>((resolve, reject) => {
      release = resolve;
      el.onended = () => resolve();
      el.onerror = () => reject(new Error("could not play the audio"));
      // Paused while this piece was being made: it starts on resume().
      if (lecture.phase !== "paused") el.play().catch(reject);
    });
  } finally {
    el.pause();
    if (current === el) current = null;
    release = null;
    URL.revokeObjectURL(url);
  }
}
// Synthesised audio per text, so the next step is ready before it is needed.
const cache = new Map<string, Promise<Float32Array>[]>();
const ready = new Set<string>();

/** How a step's text is split for the voice (the same for playing and preparing). */
function parts(text: string): string[] {
  const all = chunks(text, 220);
  // A short first part, so speech starts quickly.
  const first = all[0] && all[0].length > 80 ? chunks(all[0], 80) : all.slice(0, 1);
  return [...first, ...all.slice(1)];
}

// Texts of the open lecture that have a ready-made clip, and the download that finds them.
let covered = new Set<string>();
let audioReady: Promise<void> = Promise.resolve();

function texts(data: Lecture): string[] {
  return data.segments.flatMap((s) => (s.answer ? [s.say, s.answer] : [s.say]));
}

// Steps without a ready-made clip are made by Kokoro, which takes minutes for a lecture, so
// that starts in the background when the topic opens, into the voice's disk cache.
// Playback goes ahead of it.
let prep = 0;
export function stopPreparing() {
  prep++;
  lecture.prepared = lecture.toPrepare = 0;
}

async function prepare(data: Lecture, topicId: string) {
  const mine = ++prep;
  lecture.prepared = lecture.toPrepare = 0;
  const all = texts(data);
  audioReady = api
    .lectureAudioPrepare(topicId, all)
    .then((have) => {
      if (mine === prep) covered = new Set(all.filter((_, k) => have[k]));
    })
    .catch(() => {});
  await audioReady;
  if (mine !== prep) return;
  const rest = all.filter((t) => !covered.has(t)).flatMap(parts);
  if (!rest.length) {
    lecture.toPrepare = lecture.prepared = 1; // "voice ready"
    return;
  }
  lecture.toPrepare = rest.length;
  try {
    // Only when the voice is downloaded; never ask for the download from here.
    if (!(await assistantApi.ttsStatus(settings.tts_voice)).ready || mine !== prep) {
      lecture.toPrepare = 0;
      return;
    }
  } catch {
    lecture.toPrepare = 0;
    return;
  }
  const live = () => mine === prep;
  for (const p of rest) {
    synth(p, { background: true, live, speed: KOKORO_SPEED }).then(
      () => { if (live()) lecture.prepared++; },
      () => {},
    );
  }
}

function clip(text: string): Promise<Float32Array>[] {
  let c = cache.get(text);
  if (!c) {
    if (covered.has(text)) {
      const topic = lecture.topicId;
      // The ready-made clip; Kokoro if it cannot be read after all.
      c = [api.lectureAudioClip(topic, text).then(async (s) => {
        if (s.length) return s;
        const own = await Promise.all(parts(text).map((p) => queued(p)));
        const out = new Float32Array(own.reduce((n, a) => n + a.length, 0));
        let at = 0;
        for (const a of own) { out.set(a, at); at += a.length; }
        return out;
      })];
    } else {
      c = parts(text).map((p) => queued(p));
    }
    // A failed chunk must not stay cached, or every retry would replay the failure.
    for (const pr of c) pr.catch(() => { if (cache.get(text) === c) cache.delete(text); });
    // Remember when every chunk is ready, so a jump keeps finished audio.
    Promise.all(c).then(() => ready.add(text), () => {});
    cache.set(text, c);
    if (cache.size > 12) {
      const old = cache.keys().next().value!;
      cache.delete(old);
      ready.delete(old);
    }
  }
  return c;
}

/** Play `text` to the end (resolves early if the lecture is stopped or moved). */
async function say(text: string, mine: number): Promise<boolean> {
  for (const part of clip(text)) {
    const samples = await part;
    if (mine !== run) return false;
    if (!samples.length) continue;
    if (lecture.phase === "preparing") lecture.phase = "playing";
    await play(samples);
    if (mine !== run) return false;
  }
  // A breath between steps.
  await new Promise((r) => setTimeout(r, 350));
  return mine === run;
}

/** Stop playback. `drop`: also discard queued synthesis (when jumping elsewhere). */
function halt(drop = true) {
  run++;
  if (drop) {
    gen++;
    // Queued chunks are now cancelled: forget texts that were not finished.
    for (const t of [...cache.keys()]) if (!ready.has(t)) cache.delete(t);
  }
  current?.pause();
  current = null;
  release?.();
}

// "Listen" elsewhere in the app: stop the lecture's audio so the two voices never overlap.
onSpeak(() => {
  if (["preparing", "playing", "answer", "paused"].includes(lecture.phase)) {
    halt();
    lecture.phase = "paused";
  }
});

export function load(topicId: string, data: Lecture | null) {
  if (lecture.topicId === topicId && lecture.data === data) return;
  halt();
  cache.clear();
  ready.clear();
  Object.assign(lecture, { topicId, data, index: 0, phase: "idle", answered: false, error: "" });
  covered = new Set();
  audioReady = Promise.resolve();
  if (data) prepare(data, topicId);
  else stopPreparing();
}

/** After the voice is downloaded: prepare the open lecture's audio. */
export function prepareAgain() {
  if (lecture.data && !lecture.toPrepare) prepare(lecture.data, lecture.topicId);
}

/** Play from step `i` onwards. */
export async function playFrom(i: number, drop = true) {
  const data = lecture.data;
  if (!data) return;
  halt(drop);
  stopTts();
  const mine = run;
  lecture.phase = "preparing";
  // Wait (briefly) for the topic's ready-made audio, so it is used from the first step.
  await Promise.race([audioReady, new Promise((r) => setTimeout(r, 10_000))]);
  if (mine !== run) return;
  // Kokoro is needed only for steps without a ready-made clip.
  if (texts(data).some((t) => !covered.has(t))) {
    if (!(await voiceReady(() => playFrom(i)))) {
      if (mine === run) lecture.phase = "idle";
      return;
    }
    if (mine !== run) return;
    prepareAgain();
  }
  for (let k = Math.max(0, i); k < data.segments.length; k++) {
    const seg = data.segments[k];
    lecture.index = k;
    lecture.answered = false;
    lecture.phase = "preparing";
    lecture.error = "";
    // Start making the next step's audio while this one plays.
    const next = data.segments[k + 1];
    try {
      const done = say(seg.say, mine);
      if (next) clip(next.say);
      if (!(await done)) return;
      if (seg.question) {
        lecture.phase = "question";
        return; // resumes from answerGiven()
      }
    } catch (e) {
      if (mine !== run) return;
      lecture.error = String((e as Error)?.message ?? e);
      lecture.phase = "paused";
      return;
    }
  }
  if (mine === run) lecture.phase = "done";
}

/** The student answered (or skipped) the question: speak the answer, then carry on. */
export async function answerGiven() {
  const data = lecture.data;
  const seg = data?.segments[lecture.index];
  if (!data || !seg?.answer) return;
  halt(false);
  const mine = run;
  lecture.answered = true;
  lecture.phase = "answer";
  try {
    if (!(await say(seg.answer, mine))) return;
  } catch (e) {
    lecture.error = String((e as Error)?.message ?? e);
    lecture.phase = "paused";
    return;
  }
  if (mine === run) playFrom(lecture.index + 1, false);
}

export async function pause() {
  if (lecture.phase !== "playing" && lecture.phase !== "preparing" && lecture.phase !== "answer") return;
  current?.pause();
  lecture.phase = "paused";
}

export async function resume() {
  if (lecture.phase !== "paused") return;
  if (current) {
    lecture.phase = lecture.answered ? "answer" : "playing";
    current.playbackRate = rate();
    await current.play().catch(() => playFrom(lecture.index));
  } else {
    playFrom(lecture.index);
  }
}

export function stopLecture() {
  halt();
  lecture.phase = "idle";
}

export function go(i: number) {
  if (!lecture.data) return;
  const k = Math.min(Math.max(0, i), lecture.data.segments.length - 1);
  playFrom(k);
}
