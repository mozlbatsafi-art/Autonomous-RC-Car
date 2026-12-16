
const canvas = document.getElementById("track");
const ctx = canvas.getContext("2d");

const camera = document.getElementById("camera");
const cam = camera.getContext("2d");

const road = document.createElement("canvas");
road.width = 800;
road.height = 450;

const rctx = road.getContext("2d");

const FPS = 30;

let x = 400;
let y = 365;
let angle = Math.PI;

let running = false;
let speed = 0;
let wheel = 0;
let error = 0;
let frame = 0;
let data = [];

function drawRoad() {

    rctx.fillStyle = "#777777";
    rctx.fillRect(0, 0, 800, 450);

    rctx.beginPath();
    rctx.roundRect(120, 85, 560, 280, 125);

    rctx.strokeStyle = "#111111";
    rctx.lineWidth = 100;
    rctx.stroke();

    rctx.strokeStyle = "#ffffff";
    rctx.lineWidth = 94;
    rctx.stroke();

    rctx.setLineDash([18, 14]);
    rctx.strokeStyle = "#111111";
    rctx.lineWidth = 5;
    rctx.stroke();

    rctx.setLineDash([]);
}

function drawTrack() {

    ctx.drawImage(road, 0, 0);

    ctx.save();
    ctx.translate(x, y);
    ctx.rotate(angle);

    ctx.fillStyle = "#111111";
    ctx.fillRect(-15, -14, 10, 28);
    ctx.fillRect(8, -14, 10, 28);

    ctx.fillStyle = "#facc15";
    ctx.fillRect(-22, -11, 44, 22);

    ctx.fillStyle = "#222222";
    ctx.fillRect(3, -8, 10, 16);

    ctx.restore();
}

function drawCamera() {

    cam.fillStyle = "#bbbbbb";
    cam.fillRect(0, 0, 640, 360);

    cam.save();

    cam.translate(320, 330);
    cam.scale(3, 3);
    cam.rotate(-angle - Math.PI / 2);
    cam.translate(-x, -y);

    cam.drawImage(road, 0, 0);

    cam.restore();
}

function detectLane() {

    let centers = [];

    for (let row = 100; row <= 300; row += 5) {

        let pixels = cam.getImageData(
            0, row, 640, 1
        ).data;

        let start = -1;

        for (let col = 0; col <= 640; col++) {

            let i = col * 4;

            let dark = col < 640 &&
                pixels[i] < 65 &&
                pixels[i + 1] < 65 &&
                pixels[i + 2] < 65;

            if (dark && start === -1) {
                start = col;
            }

            if (!dark && start !== -1) {

                let size = col - start;
                let center = (start + col) / 2;

                let left = (start - 8) * 4;
                let right = (col + 8) * 4;

                let whiteSides =
                    start >= 8 &&
                    col + 8 < 640 &&
                    pixels[left] > 200 &&
                    pixels[left + 1] > 200 &&
                    pixels[left + 2] > 200 &&
                    pixels[right] > 200 &&
                    pixels[right + 1] > 200 &&
                    pixels[right + 2] > 200;

                if (size >= 8 &&
                    size <= 40 &&
                    whiteSides) {

                    centers.push({
                        x: center,
                        y: row
                    });
                }

                start = -1;
            }
        }
    }

    if (centers.length < 3) {
        return null;
    }

    let total = 0;

    centers.forEach(point => {

        total += point.x;

        cam.fillStyle = "#00ff00";
        cam.beginPath();
        cam.arc(point.x, point.y, 3, 0, Math.PI * 2);
        cam.fill();
    });

    let target = total / centers.length;

    cam.strokeStyle = "#00ff00";
    cam.lineWidth = 3;

    cam.beginPath();
    cam.moveTo(320, 330);
    cam.lineTo(target, 210);
    cam.stroke();

    return target - 320;
}



function calculateControl() {

    if (error === null) {
        wheel = 0;
        speed = 0;
        return;
    }

    wheel = Math.max(
        -30, Math.min(30, error * 0.3)
    );

    speed = 60 - Math.abs(wheel);
}

function moveCar() {

    angle += wheel * Math.PI / 180 * 0.12;

    x += Math.cos(angle) * speed / 25;
    y += Math.sin(angle) * speed / 25;
}

function drawOverlay() {

    cam.fillStyle = "#00ff00";
    cam.font = "18px Arial";

    cam.fillText(
        "Wheel: " + wheel.toFixed(1), 15, 30
    );

    cam.fillText(
        "Speed: " + speed.toFixed(1) + "%", 15, 55
    );

    if (error === null) {

        cam.fillStyle = "#ff0000";
        cam.fillText("LANE LOST - STOP", 15, 80);

    } else {

        cam.fillText(
            "Lane Error: " + error.toFixed(1),
            15, 80
        );
    }
}

function updateDashboard() {

    document.getElementById("speed").textContent =
        speed.toFixed(1) + "%";

    document.getElementById("wheel").textContent =
        wheel.toFixed(1) + "°";

    document.getElementById("error").textContent =
        error === null ? "Lost" : error.toFixed(1);

    document.getElementById("status").textContent =
        running
            ? (error === null ? "Lane Lost" : "Running")
            : "Stopped";
}

function update() {

    drawTrack();
    drawCamera();

    error = detectLane();

    if (running) {

        calculateControl();
        moveCar();

        data.push([
            (frame / FPS).toFixed(3),
            frame,
            wheel.toFixed(2),
            speed.toFixed(2)
        ]);

        frame++;
    }

    drawOverlay();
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

    data.forEach(row => {
        csv += row.join(",") + "\n";
    });

    let blob = new Blob([csv], {
        type: "text/csv"
    });

    let url = URL.createObjectURL(blob);
    let link = document.createElement("a");

    link.href = url;
    link.download = "simulation_data.csv";
    link.click();

    URL.revokeObjectURL(url);
};

drawRoad();
setInterval(update, 1000 / FPS);
update();
