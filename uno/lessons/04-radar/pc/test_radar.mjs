// Run the exact parser embedded in the offline page, without a browser or board.
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {runInNewContext} from "node:vm";

const read = name => readFileSync(new URL(name, import.meta.url), "utf8").trim().replace(/\r\n/g, "\n");
const html = read("radar.html");
const sample = read("sample_radar.txt");
assert.equal(html.match(/<script id="sample" type="text\/plain">([\s\S]*?)<\/script>/)[1], sample);
const source = html.match(/<script id="parser">([\s\S]*?)<\/script>/)[1];
const parse = runInNewContext(source + "\nparseRadarLine");
const readings = sample.split("\n").map(parse).filter(Boolean);
assert.equal(readings.length, 35);
assert.equal(readings.filter(r => r.distance === 0).length, 5);
assert.deepEqual({...parse("angle:90,distance:29\r")}, {angle: 90, distance: 29});
for (const bad of ["", "90,29", "angle:181,distance:1", "angle:90,distance:-1",
                   "angle:90,distance:2.5", "xangle:90,distance:29", "angle:90,distance:29 cm"]) {
  assert.equal(parse(bad), null, bad);
}
console.log("Radar display: 35 readings, 5 timeouts. Embedded sample matches. Invalid lines ignored.");
