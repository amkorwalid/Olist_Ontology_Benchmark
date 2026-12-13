// Grouped horizontal bars drawn as SVG: one group per model, one bar per condition.
// Bars are at most 14px thick with a 2px gap, rounded at the data end only; the value sits at the tip,
// details are in the tooltip (hover or keyboard focus) and in the table view under the charts.

const SVG = "http://www.w3.org/2000/svg";
const BAR = 14, GAP = 2, GROUP_PAD = 14, LABEL_W = 150, TIP_W = 52, AXIS_H = 22;

function svg(tag, attrs = {}) {
  const node = document.createElementNS(SVG, tag);
  for (const [k, v] of Object.entries(attrs)) node.setAttribute(k, v);
  return node;
}

export function conditionColor(c) {
  return getComputedStyle(document.documentElement).getPropertyValue(`--c-${c}`).trim();
}

// a bar with only its data end rounded (radius 4), square at the baseline
function barPath(x0, y, w, h) {
  const r = Math.min(4, w, h / 2);
  if (w <= 0) return "";
  return `M${x0},${y} H${x0 + w - r} Q${x0 + w},${y} ${x0 + w},${y + r} V${y + h - r} Q${x0 + w},${y + h} ${x0 + w - r},${y + h} H${x0} Z`;
}

const tooltip = () => document.getElementById("tooltip");

function showTip(event, item) {
  const tip = tooltip();
  tip.replaceChildren();
  const value = document.createElement("div");
  value.className = "tt-value";
  value.textContent = item.label;
  const who = document.createElement("div");
  const key = document.createElement("span");
  key.className = "tt-key";
  key.style.background = conditionColor(item.series);
  who.append(key, document.createTextNode(`${item.group} · ${item.seriesName}`));
  tip.append(value, who);
  if (item.detail) {
    const sub = document.createElement("div");
    sub.className = "tt-sub";
    sub.textContent = item.detail;
    tip.append(sub);
  }
  tip.hidden = false;
  let x, y;
  if (event.type === "focus") {
    const box = event.target.getBoundingClientRect();
    x = box.right + 10; y = box.top - 6;
  } else {
    x = event.clientX + 14; y = event.clientY + 12;
  }
  const w = tip.offsetWidth, h = tip.offsetHeight;
  tip.style.left = `${Math.min(x, window.innerWidth - w - 8)}px`;
  tip.style.top = `${Math.min(y, window.innerHeight - h - 8)}px`;
}

function hideTip() { tooltip().hidden = true; }

/**
 * items: [{group, series, seriesName, value, label, detail}]
 * options: {groups (order), series (order), max, ticks: [values], tickFormat}
 */
export function barChart(container, items, options) {
  const draw = () => {
    const width = Math.max(container.clientWidth, 280);
    const groups = options.groups.filter(g => items.some(i => i.group === g));
    const rowsPer = g => options.series.filter(s => items.some(i => i.group === g && i.series === s));
    const heights = groups.map(g => rowsPer(g).length * (BAR + GAP) - GAP);
    const height = AXIS_H + heights.reduce((a, h) => a + h + GROUP_PAD, 0);
    const labelW = Math.min(LABEL_W, width * 0.35);
    const plotW = width - labelW - TIP_W;
    const x = v => labelW + (Math.max(0, v) / options.max) * plotW;

    const root = svg("svg", { width, height, viewBox: `0 0 ${width} ${height}`, role: "img",
                               "aria-label": options.title || "bar chart" });
    const axis = svg("g", { class: "axis" });
    for (const t of options.ticks) {
      axis.append(svg("line", { class: "gridline", x1: x(t), x2: x(t), y1: AXIS_H - 4, y2: height - GROUP_PAD / 2 }));
      const label = svg("text", { x: x(t), y: 12, "text-anchor": "middle" });
      label.textContent = options.tickFormat(t);
      axis.append(label);
    }
    root.append(axis);

    let y = AXIS_H;
    groups.forEach((g, gi) => {
      const series = rowsPer(g);
      const name = svg("text", { x: labelW - 10, y: y + heights[gi] / 2 + 4, "text-anchor": "end" });
      name.textContent = g;
      root.append(name);
      series.forEach((s, si) => {
        const item = items.find(i => i.group === g && i.series === s);
        const top = y + si * (BAR + GAP);
        const bar = svg("g", { class: "bar", tabindex: 0, role: "img",
                               "aria-label": `${g}, ${item.seriesName}: ${item.label}${item.detail ? ", " + item.detail : ""}` });
        // the hit area is the whole row, larger than the painted bar
        bar.append(svg("rect", { class: "hit", x: labelW, y: top - GAP / 2, width: plotW + TIP_W, height: BAR + GAP,
                                 fill: "transparent" }));
        bar.append(svg("path", { class: "mark", d: barPath(labelW, top, x(item.value) - labelW, BAR),
                                 fill: conditionColor(s) }));
        const tip = svg("text", { x: x(item.value) + 5, y: top + BAR / 2 + 4, "font-size": 11 });
        tip.textContent = item.label;
        bar.append(tip);
        bar.addEventListener("pointermove", e => showTip(e, item));
        bar.addEventListener("pointerleave", hideTip);
        bar.addEventListener("focus", e => showTip(e, item));
        bar.addEventListener("blur", hideTip);
        root.append(bar);
      });
      y += heights[gi] + GROUP_PAD;
    });
    container.replaceChildren(root);
  };
  draw();
  const observer = new ResizeObserver(() => { if (container.isConnected) draw(); else observer.disconnect(); });
  observer.observe(container);
  return draw;
}

export function legend(conditions, names) {
  const box = document.createElement("div");
  box.className = "legend";
  for (const c of conditions) {
    const item = document.createElement("span");
    const swatch = document.createElement("span");
    swatch.className = "swatch";
    swatch.style.background = conditionColor(c);
    item.append(swatch, document.createTextNode(names[c]));
    box.append(item);
  }
  return box;
}
