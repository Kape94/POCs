let shouldKeepRunning = true;

let blue = 0.0;
const colorIncrement = 0.01;

let gl = null;

function main() {
  const canvas = document.querySelector("#rendering-area");
  const outputField = document.getElementById("output-text-field");

  gl = canvas.getContext("webgl");
  if (gl === null) {
    outputField.value = "Couldn`t create gl context";
  }

  runMainLoop();

  setTimeout(() => {
    shouldKeepRunning = false;
  }, 5000);
}

function runMainLoop() {
  if (!shouldKeepRunning) return;

  update();
  gl.clearColor(0.0, 0.0, blue, 1.0);
  gl.clear(gl.COLOR_BUFFER_BIT);

  requestAnimationFrame(runMainLoop);
}

function update() {
  blue += colorIncrement;
  if (blue > 1.0) blue = 0.0;
}

main();
