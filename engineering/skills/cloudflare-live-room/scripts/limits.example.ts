// In the project: src/limits.ts
/** The number of the messages between the line and the helper. Up with any change the other side would misread. */
export const SHAPE = 1;

const MIN = 60_000,
  HOUR = 60 * MIN;
export const ROOMS = ['main', 'test'];
export const TEXT = 300; // characters of a question
export const MESSAGE = 2_000; // characters of one message from a browser
export const KEEP = 24 * HOUR; // how long an answered question stays
export const WAIT = 10 * MIN; // how long a question waits for an answer
export const ANSWER = 2 * MIN; // the longest answer
export const STONE = HOUR; // how long a finished row is remembered without its text
export const TRIES = 5;
export const WALL = 50; // items a new visitor gets
export const REPORTS = 3; // choose your own, and tell nobody
export const A_MINUTE = { text: 3, net: 30, join: 200, report: 5 };
export const OPEN_SOCKETS = 100; // of one network address: a meetup sits behind one
export const WAITING = 50;
export const A_DAY: Record<string, number> = { main: 300, test: 50 }; // texts given to the model: each costs, in the test room too
