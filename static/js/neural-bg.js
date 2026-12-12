/* ==========================================================================
   Subtle AI Neural Network Canvas Animation (Hero Background)
   ========================================================================== */
(function () {
    const canvas = document.getElementById("neuralCanvas");
    if (!canvas) return;

    const prefersReducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (prefersReducedMotion) return;

    const ctx = canvas.getContext("2d");
    let width = 0;
    let height = 0;
    let nodes = [];
    let animationFrameId = null;

    function getThemeColors() {
        const isLight = document.documentElement.getAttribute("data-theme") === "light";
        return isLight
            ? { node: "rgba(2, 132, 199, 0.35)", line: "rgba(79, 70, 229, 0.14)" }
            : { node: "rgba(56, 189, 248, 0.48)", line: "rgba(129, 140, 248, 0.16)" };
    }

    function resize() {
        const rect = canvas.parentElement.getBoundingClientRect();
        width = canvas.width = rect.width;
        height = canvas.height = rect.height;

        const targetCount = Math.min(48, Math.max(20, Math.floor((width * height) / 26000)));
        nodes = Array.from({ length: targetCount }, () => ({
            x: Math.random() * width,
            y: Math.random() * height,
            vx: (Math.random() - 0.5) * 0.42,
            vy: (Math.random() - 0.5) * 0.42,
            r: Math.random() * 1.8 + 1.2,
        }));
    }

    function draw() {
        ctx.clearRect(0, 0, width, height);
        const colors = getThemeColors();
        const maxDist = 145;

        for (let i = 0; i < nodes.length; i++) {
            const a = nodes[i];
            a.x += a.vx;
            a.y += a.vy;

            if (a.x < 0 || a.x > width) a.vx *= -1;
            if (a.y < 0 || a.y > height) a.vy *= -1;

            ctx.beginPath();
            ctx.arc(a.x, a.y, a.r, 0, Math.PI * 2);
            ctx.fillStyle = colors.node;
            ctx.fill();

            for (let j = i + 1; j < nodes.length; j++) {
                const b = nodes[j];
                const dx = a.x - b.x;
                const dy = a.y - b.y;
                const dist = Math.hypot(dx, dy);

                if (dist < maxDist) {
                    const alpha = (1 - dist / maxDist) * 0.9;
                    ctx.beginPath();
                    ctx.moveTo(a.x, a.y);
                    ctx.lineTo(b.x, b.y);
                    ctx.strokeStyle = colors.line;
                    ctx.globalAlpha = alpha;
                    ctx.lineWidth = 1;
                    ctx.stroke();
                    ctx.globalAlpha = 1;
                }
            }
        }

        animationFrameId = requestAnimationFrame(draw);
    }

    let resizeTimer;
    window.addEventListener("resize", () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(resize, 150);
    });

    resize();
    draw();

    document.addEventListener("visibilitychange", () => {
        if (document.hidden && animationFrameId) {
            cancelAnimationFrame(animationFrameId);
            animationFrameId = null;
        } else if (!document.hidden && !animationFrameId) {
            draw();
        }
    });
})();
