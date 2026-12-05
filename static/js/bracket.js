document.addEventListener("DOMContentLoaded", function () {

    const rounds = [
        { id: "round-1", count: 8 },
        { id: "round-2", count: 4 },
        { id: "round-3", count: 2 },
        { id: "round-4", count: 1 }
    ];

    const wrapper = document.querySelector(".bracket-wrapper");
    const scrollBox = document.querySelector(".bracket-scroll");
    const svg = document.querySelector("#connector-lines");

    // สร้างการ์ด - เหมือนเดิม
    rounds.forEach((round, roundIndex) => {
        const container = document.getElementById(round.id);
        for (let i = 0; i < round.count; i++) {
            const match = document.createElement("div");
            match.className = "match";
            match.dataset.round = roundIndex + 1;
            match.dataset.match = i + 1;
            const teamA = document.createElement("div");
            teamA.className = "team";
            teamA.innerHTML = `<span class="team-number">TBD</span><span>${roundIndex === 0 ? "รอจับสลาก" : "ผู้ชนะคู่ก่อนหน้า"}</span>`;
            const teamB = document.createElement("div");
            teamB.className = "team";
            teamB.innerHTML = `<span class="team-number">TBD</span><span>${roundIndex === 0 ? "รอจับสลาก" : "ผู้ชนะคู่ถัดไป"}</span>`;
            match.appendChild(teamA);
            match.appendChild(teamB);
            container.appendChild(match);
        }
    });

    function positionMatches() {
        const base = document.querySelector('[data-round="1"] .matches');
        const baseHeight = base.clientHeight;
        const matchHeight = 74;
        rounds.forEach((round, roundIndex) => {
            const matches = [...document.querySelectorAll(`#${round.id} .match`)];
            const groupSize = 2 ** roundIndex;
            const slotHeight = baseHeight / 8;
            matches.forEach((match, i) => {
                const center = slotHeight * groupSize * (i + 0.5);
                match.style.top = `${center - matchHeight / 2}px`;
            });
        });
    }

    // ===== แก้จุดนี้: หาตำแหน่งแบบไม่โดน scale หลอก =====
    function getPosInWrapper(el) {
        let x = 0, y = 0;
        let node = el;
        // เดินขึ้นไปทีละชั้น จนถึง wrapper แล้วบวก offset เข้าไป
        while (node && node !== wrapper) {
            x += node.offsetLeft;
            y += node.offsetTop;
            node = node.offsetParent;
        }
        return { x, y, w: el.offsetWidth, h: el.offsetHeight };
    }

    function drawLines() {
        svg.innerHTML = "";
        const svgWidth = 1120;
        const svgHeight = 780;
        svg.setAttribute("viewBox", `0 0 ${svgWidth} ${svgHeight}`);
        svg.setAttribute("width", svgWidth);
        svg.setAttribute("height", svgHeight);

        for (let r = 1; r <= 3; r++) {
            const currentMatches = [...document.querySelectorAll(`.round-${r} .match`)];
            const nextMatches = [...document.querySelectorAll(`.round-${r + 1} .match`)];

            currentMatches.forEach((match, i) => {
                const nextMatch = nextMatches[Math.floor(i / 2)];
                if (!nextMatch) return;

                const a = getPosInWrapper(match);
                const b = getPosInWrapper(nextMatch);

                // จุดเริ่ม: ขอบขวากลางของการ์ดปัจจุบัน
                const startX = a.x + a.w;
                const startY = a.y + a.h / 2;
                // จุดจบ: ขอบซ้ายกลางของการ์ดถัดไป
                const endX = b.x;
                const endY = b.y + b.h / 2;
                const middleX = (startX + endX) / 2;

                const path = document.createElementNS("http://www.w3.org/2000/svg", "path");
                path.setAttribute("d", `M ${startX} ${startY} H ${middleX} V ${endY} H ${endX}`);
                svg.appendChild(path);
            });
        }
    }

    function fitBracket() {
        wrapper.style.transform = "scale(1)";
        scrollBox.style.height = "auto";
        const availableWidth = scrollBox.clientWidth;
        const originalWidth = 1120;
        if (availableWidth >= originalWidth) return;
        const scale = availableWidth / originalWidth;
        wrapper.style.transform = `scale(${scale})`;
        scrollBox.style.height = (wrapper.offsetHeight * scale + 20) + "px";
    }

    function renderBracket() {
        // ลำดับสำคัญ: 1.จัดตำแหน่ง 2.วาดเส้น 3.ค่อยย่อจอ
        // ต้องวาดเส้นก่อนย่อ เพราะเส้นใช้พิกัดจริง 1120
        positionMatches();
        drawLines();
        fitBracket();
    }

    renderBracket();
    window.addEventListener("resize", renderBracket);
});