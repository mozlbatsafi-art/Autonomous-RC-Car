
const canvas = document.getElementById("track");
const ctx = canvas.getContext("2d");

const camera = document.getElementById("camera");
const cam = camera.getContext("2d");

let running = false;
let x = 400;
let y = 365;
let angle = Math.PI;
let speed = 0;
let wheel = 0;
let error = 0;
let frame = 0;
let data = [];

const FPS = 30;
const RX = 280;
const RY = 140;

function drawTrack() {
    ctx.fillStyle = "#245c36";
    ctx.fillRect(0, 0, 800, 450);

    ctx.beginPath();
    ctx.ellipse(400, 225, RX, RY, 0, 0, Math.PI * 2);

    ctx.strokeStyle = "white";
    ctx.lineWidth = 94;
    ctx.stroke();

    ctx.strokeStyle = "#424750";
    ctx.lineWidth = 86;
    ctx.stroke();

    ctx.setLineDash([15, 15]);
    ctx.strokeStyle = "#facc15";
    ctx.lineWidth = 2;
    ctx.stroke();
    ctx.setLineDash([]);
}

function drawCar() {
    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angle);

    ctx.fillStyle = "#111111";
    ctx.fillRect(-15, -15, 10, 30);
    ctx.fillRect(8, -15, 10, 30);

    ctx.fillStyle = "#38bdf8";
    ctx.fillRect(-22, -12, 44, 24);

    ctx.fillStyle = "#ffffff";
    ctx.fillRect(5, -9, 10, 18);

    ctx.strokeStyle = "#22c55e";
    ctx.lineWidth = 3;

    ctx.beginPath();
    ctx.moveTo(22, 0);
    ctx.lineTo(65, 0);
    ctx.stroke();

    ctx.restore();
}

function normalizeAngle(a) {
    return Math.atan2(Math.sin(a), Math.cos(a));
}

function clamp(value, min, max) {
    return Math.max(min, Math.min(max, value));
}

function controlCar() {
    let t = Math.atan2(
        (y - 225) / RY,
        (x - 400) / RX
    );

    let centerX = 400 + RX * Math.cos(t);
    let centerY = 225 + RY * Math.sin(t);

    error = Math.hypot(x - centerX, y - centerY);

    let targetX = 400 + RX * Math.cos(t + 0.15);
    let targetY = 225 + RY * Math.sin(t + 0.15);

    let targetAngle = Math.atan2(
        targetY - y,
        targetX - x
    );

    let difference = normalizeAngle(targetAngle - angle);

    wheel = clamp(
        difference * 180 / Math.PI,
        -30,
        30
    );

    speed = Math.max(20, 60 - Math.abs(wheel));

    angle += wheel * Math.PI / 180 * 0.15;

    x += Math.cos(angle) * speed / 20;
    y += Math.sin(angle) * speed / 20;
}

function drawCamera() {
    cam.fillStyle = "#87ceeb";
    cam.fillRect(0, 0, 640, 150);

    cam.fillStyle = "#245c36";
    cam.fillRect(0, 150, 640, 210);

    let shift = wheel * 3;

    cam.fillStyle = "#424750";
    cam.beginPath();
    cam.moveTo(280 + shift, 150);
    cam.lineTo(360 + shift, 150);
    cam.lineTo(590, 360);
    cam.lineTo(50, 360);
    cam.closePath();
    cam.fill();

    cam.strokeStyle = "white";
    cam.lineWidth = 4;

    cam.beginPath();
    cam.moveTo(280 + shift, 150);
    cam.lineTo(50, 360);
    cam.moveTo(360 + shift, 150);
    cam.lineTo(590, 360);
    cam.stroke();

    cam.strokeStyle = "#22c55e";
    cam.lineWidth = 3;

    cam.beginPath();
    cam.moveTo(320, 360);
    cam.lineTo(320 + shift, 150);
    cam.stroke();

    cam.fillStyle = "white";
    cam.font = "18px Arial";

    cam.fillText("Speed: " + speed.toFixed(0) + "%", 15, 30);
    cam.fillText("Wheel: " + wheel.toFixed(1) + " deg", 15, 55);
    cam.fillText("Lane Error: " + error.toFixed(1), 15, 80);
}

function updateDashboard() {
    document.getElementById("speed").textContent =
        speed.toFixed(0) + "%";

    document.getElementById("wheel").textContent =
        wheel.toFixed(1) + "°";

    document.getElementById("error").textContent =
        error.toFixed(1);

    document.getElementById("status").textContent =
        running ? "Running" : "Stopped";
}

function saveData() {
    data.push([
        (frame / FPS).toFixed(3),
        frame,
        wheel.toFixed(2),
        speed.toFixed(2)
    ]);

    frame++;
}

function update() {
    if (running) {
        controlCar();
        saveData();
    }

    drawTrack();
    drawCar();
    drawCamera();
    updateDashboard();
}

document.getElementById("start").onclick = function () {
    running = true;
};

document.getElementById("stop").onclick = function () {
    running = false;
    speed = 0;
    wheel = 0;
};

document.getElementById("reset").onclick = function () {
    running = false;

    x = 400;
    y = 365;
    angle = Math.PI;

    speed = 0;
    wheel = 0;
    error = 0;
    frame = 0;
    data = [];

    update();
};

document.getElementById("download").onclick = function () {
    let csv = "time,frame,wheel,speed\n";

    data.forEach(function (row) {
        csv += row.join(",") + "\n";
    });

    let blob = new Blob([csv], {
        type: "text/csv"
    });

    let url = URL.createObjectURL(blob);
    let link = document.createElement("a");

    link.href = url;
    link.download = "driving_data.csv";
    link.click();

    URL.revokeObjectURL(url);
};

setInterval(update, 1000 / FPS);
update();
