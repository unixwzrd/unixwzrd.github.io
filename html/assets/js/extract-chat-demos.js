// Adapted from Extract Chat 1.1's quadratic_preview.py and claude_charts.py.
// Only the trusted renderers and static example values belong here, never an exported chat.
(() => {
  function showDemo(card) {
    const wrapper = card.closest('.ec-demo');
    wrapper.querySelector('figcaption a').textContent = 'Enlarge the original screenshot';
    card.hidden = false;
    wrapper.classList.add('is-live');
  }


  const fmt = n => n === 0 ? '0' : String(Number(n.toPrecision(6)));
  const ticks = (low, high, divisions) => {
    const rough = (high-low)/divisions;
    const magnitude = 10**Math.floor(Math.log10(rough));
    const step = [1, 2, 5].map(x => x*magnitude).find(x => x >= rough) ?? 10*magnitude;
    const start = Math.ceil(low/step), end = Math.floor(high/step);
    return Array.from({length:Math.max(0,end-start+1)}, (_, i) => (start+i)*step);
  };
  const grid = (card, direction, values, position) => {
    [...card.querySelector('.quadratic-grid-' + direction).children].forEach((tick, i) => {
      tick.setAttribute('visibility', i < values.length ? 'visible' : 'hidden');
      if (i >= values.length) return;
      const xy = position(values[i]);
      tick.setAttribute('transform', 'translate(' + (direction === 'x' ? xy + ' 0' : '0 ' + xy) + ')');
      tick.querySelector('text').textContent = fmt(values[i]);
    });
  };
  for (const card of document.querySelectorAll('.ec-demo .quadratic-preview')) {
    const controls = card.querySelector('.quadratic-controls');
    if (!controls) continue;
    const sliders = [...'abc'].map(key => {
      const label = document.createElement('label');
      const name = document.createElement('span');
      name.textContent = key;
      const value = document.createElement('output');
      const field = document.createElement('input');
      const saved = Number(controls.dataset[key]);
      field.type = 'range';
      field.setAttribute('aria-label', key + ' coefficient');
      [field.min, field.max, field.step] = controls.dataset[key + 'Range'].split(' ');
      field.value = field.defaultValue = String(saved);
      value.textContent = fmt(saved);
      label.append(name, value, field);
      controls.append(label);
      return {field, value};
    });
    const fields = sliders.map(slider => slider.field);
    const reset = document.createElement('button');
    reset.type = 'button';
    reset.textContent = 'Reset';
    controls.append(reset);
    const plot = card.querySelector('polyline');
    const axis = card.querySelector('.quadratic-axis');
    const dots = [...card.querySelectorAll('circle')];
    const status = card.querySelector('.quadratic-summary');
    const update = () => {
      const [a, b, c] = fields.map(f => f.valueAsNumber);
      sliders.forEach(({field, value}) => { value.textContent = fmt(field.valueAsNumber); });
      const d = b*b - 4*a*c;
      let roots = [], summary;
      if (a === 0) {
        if (b !== 0) roots = [-c/b];
        summary = b !== 0 ? 'Linear equation. Root: ' + fmt(roots[0]) + '.' :
          (c === 0 ? 'Every x is a solution.' : 'No solution.');
      } else if (d < 0) {
        summary = 'Discriminant: ' + fmt(d) + '. No real roots (two complex roots).';
      } else if (d === 0) {
        roots = [-b/(2*a)];
        summary = 'Discriminant: 0. Repeated root: ' + fmt(roots[0]) + '.';
      } else {
        const q = -(b + (b < 0 ? -1 : 1)*Math.sqrt(d))/2;
        roots = [q/a, c/q].sort((x, y) => x-y);
        summary = 'Discriminant: ' + fmt(d) + '. Roots: ' + roots.map(fmt).join(', ') + '.';
      }
      const vertex = a === 0 ? 0 : -b/(2*a);
      const extent = Math.min(1e8, Math.max(5, ...[vertex, ...roots].filter(Number.isFinite).map(x => Math.abs(x)*1.2)));
      const y = x => (a*x+b)*x+c;
      const heights = [0, y(-extent), y(0), y(extent), y(Math.max(-extent, Math.min(extent, vertex)))];
      const lo = Math.min(...heights), hi = Math.max(...heights), pad = Math.max((hi-lo)*0.08, 0.1);
      const px = x => 36 + (x/extent+1)*230;
      const py = y => 18 + (hi+pad-y)/(hi-lo+2*pad)*220;
      const points = Array.from({length:81}, (_, i) => {
        const x = extent*(i/40-1);
        return px(x) + ',' + py(y(x));
      });
      plot.setAttribute('points', points.join(' '));
      for (const attr of ['y1', 'y2']) axis.setAttribute(attr, py(0));
      grid(card, 'x', ticks(-extent, extent, 10), px);
      grid(card, 'y', ticks(lo-pad, hi+pad, 6), py);
      dots.forEach((dot, i) => {
        const visible = i < roots.length && Math.abs(roots[i]) <= extent;
        dot.setAttribute('visibility', visible ? 'visible' : 'hidden');
        if (visible) {
          dot.setAttribute('cx', px(roots[i]));
          dot.setAttribute('cy', py(0));
        }
      });
      status.textContent = summary;
    };
    controls.addEventListener('input', update);
    reset.addEventListener('click', () => {
      fields.forEach(f => { f.value = f.defaultValue; });
      update();
    });
    update();
    showDemo(card);
  }

  for (const card of document.querySelectorAll('.ec-demo .claude-threshold')) {
    if (!window.Chart) continue;
    const sales = {Espresso: 18, Latte: 84, Mocha: 54, 'Cold brew': 72, Cappuccino: 48, Tea: 24};
    const labels = Object.keys(sales), amounts = Object.values(sales);
    const slider = card.querySelector('input'), canvas = card.querySelector('canvas');
    const ink = '#dee7ff';
    const chart = new Chart(canvas, {
      type: 'bar',
      data: {labels, datasets: [{data: amounts, backgroundColor: '#338ced', maxBarThickness: 36, borderRadius: 4}]},
      options: {
        responsive: true, maintainAspectRatio: false, animation: false,
        layout: {padding: {top: 22}},
        plugins: {legend: {display: false}, tooltip: {callbacks: {label: item => '$' + item.parsed.y}}},
        scales: {
          y: {min: 0, max: Number(slider.max), ticks: {color: ink, callback: v => '$' + v}, grid: {color: '#2b394f'}},
          x: {ticks: {color: ink, autoSkip: false, maxRotation: 55}, grid: {display: false}}
        }
      },
      plugins: [{id: 'threshold', afterDatasetsDraw(c) {
        const {ctx, chartArea, scales} = c;
        ctx.save();
        ctx.font = '13px sans-serif';
        ctx.fillStyle = ink;
        ctx.textAlign = 'center';
        c.getDatasetMeta(0).data.forEach((bar, i) => {
          const value = c.data.datasets[0].data[i];
          if (value !== null) ctx.fillText('$' + value, bar.x, bar.y - 7);
        });
        if (+slider.value > 0) {
          const y = scales.y.getPixelForValue(+slider.value);
          ctx.strokeStyle = '#a9bddb';
          ctx.setLineDash([6, 4]);
          ctx.beginPath();
          ctx.moveTo(chartArea.left, y);
          ctx.lineTo(chartArea.right, y);
          ctx.stroke();
        }
        ctx.restore();
      }}]
    });
    function update() {
      const min = +slider.value;
      const kept = amounts.map(v => v >= min ? v : null);
      const count = kept.filter(v => v !== null).length;
      card.querySelector('output').textContent = '$' + min;
      card.querySelector('p').textContent = 'Showing ' + count + ' of ' + amounts.length + ' drinks';
      canvas.setAttribute('aria-label', labels.map((name, i) => kept[i] === null ? '' : name + ' $' + kept[i]).filter(Boolean).join(', ') || 'No bars shown');
      chart.data.datasets[0].data = kept;
      chart.update();
    }
    slider.addEventListener('input', update);
    card.querySelector('button')?.addEventListener('click', () => { slider.value = 0; update(); });
    update();
    showDemo(card);
    chart.resize();
  }
})();

