import { createWidget, widget, align, prop } from '@zos/ui';
import { Time, Battery, Step, Weather } from '@zos/sensor';

const WHITE = 0xFFFFFF;
const MUTED = 0x9CA3AF;
const STEP_COLOR = 0x34D399;   // Mint green
const BAT_COLOR = 0x38BDF8;    // Electric cyan-blue
const TEMP_COLOR = 0xFB923C;   // Warm amber-orange

WatchFace({
  build() {
    // 1. Pure black background with gauge tracks & subtle bottom icons (390x450)
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      src: 'bg.png'
    });

    // 2. Top Date: SAT DEC 26
    const dateText = createWidget(widget.TEXT, {
      x: 0,
      y: 26,
      w: 390,
      h: 34,
      color: MUTED,
      text_size: 24,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: 'SAT DEC 26'
    });

    // 3. Oversized Tall Condensed Time (HH:MM) using custom PNG digits
    const h1Img = createWidget(widget.IMG, { x: 20,  y: 76, w: 76, h: 190, src: 'digits/0.png' });
    const h2Img = createWidget(widget.IMG, { x: 100, y: 76, w: 76, h: 190, src: 'digits/0.png' });
    createWidget(widget.IMG,               { x: 180, y: 76, w: 30, h: 190, src: 'digits/colon.png' });
    const m1Img = createWidget(widget.IMG, { x: 214, y: 76, w: 76, h: 190, src: 'digits/0.png' });
    const m2Img = createWidget(widget.IMG, { x: 294, y: 76, w: 76, h: 190, src: 'digits/0.png' });

    // 4. Bottom Left Circle: STEPS (cx=72, cy=357, d=106)
    const stepArc = createWidget(widget.ARC, {
      x: 19,
      y: 304,
      w: 106,
      h: 106,
      start_angle: -135,
      end_angle: -135,
      line_width: 9,
      color: STEP_COLOR
    });

    const stepText = createWidget(widget.TEXT, {
      x: 24,
      y: 334,
      w: 96,
      h: 42,
      color: WHITE,
      text_size: 26,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '0'
    });

    // 5. Bottom Middle Circle: BATTERY (cx=195, cy=357, d=106)
    const batArc = createWidget(widget.ARC, {
      x: 142,
      y: 304,
      w: 106,
      h: 106,
      start_angle: -135,
      end_angle: -135,
      line_width: 9,
      color: BAT_COLOR
    });

    const batText = createWidget(widget.TEXT, {
      x: 147,
      y: 334,
      w: 96,
      h: 42,
      color: WHITE,
      text_size: 26,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '--%'
    });

    // 6. Bottom Right Circle: TEMP (cx=318, cy=357, d=106)
    const tempArc = createWidget(widget.ARC, {
      x: 265,
      y: 304,
      w: 106,
      h: 106,
      start_angle: -135,
      end_angle: 135,
      line_width: 9,
      color: TEMP_COLOR
    });

    const tempText = createWidget(widget.TEXT, {
      x: 270,
      y: 334,
      w: 96,
      h: 42,
      color: WHITE,
      text_size: 28,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '--°'
    });

    const tempRangeText = createWidget(widget.TEXT, {
      x: 274,
      y: 390,
      w: 88,
      h: 22,
      color: MUTED,
      text_size: 16,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '--  --'
    });

    // --- Sensors & Live Updates ---
    const time = new Time();
    const battery = new Battery();
    const step = new Step();
    const weather = new Weather();

    const weekDays = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
    const months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];

    const formatSteps = (val) => {
      if (val >= 10000) return `${(val / 1000).toFixed(1)}k`;
      if (val >= 1000) return `${(val / 1000).toFixed(1)}k`;
      return String(val);
    };

    const updateAll = () => {
      // Time
      const hh = String(time.getHours()).padStart(2, '0');
      const mm = String(time.getMinutes()).padStart(2, '0');
      h1Img.setProperty(prop.SRC, `digits/${hh[0]}.png`);
      h2Img.setProperty(prop.SRC, `digits/${hh[1]}.png`);
      m1Img.setProperty(prop.SRC, `digits/${mm[0]}.png`);
      m2Img.setProperty(prop.SRC, `digits/${mm[1]}.png`);

      // Date
      const wStr = weekDays[(time.getDay() || 1) - 1] || 'MON';
      const mStr = months[(time.getMonth() || 1) - 1] || 'JAN';
      const dStr = String(time.getDate());
      dateText.setProperty(prop.TEXT, `${wStr} ${mStr} ${dStr}`);

      // Steps
      const curSteps = step.getCurrent() || 0;
      const targetSteps = step.getTarget() || 10000;
      const stepRatio = Math.min(curSteps / targetSteps, 1);
      stepText.setProperty(prop.TEXT, formatSteps(curSteps));
      stepArc.setProperty(prop.END_ANGLE, Math.round(-135 + stepRatio * 270));

      // Battery
      const batVal = battery.getCurrent();
      const batRatio = Math.max(0, Math.min(batVal / 100, 1));
      batText.setProperty(prop.TEXT, `${batVal}%`);
      batArc.setProperty(prop.END_ANGLE, Math.round(-135 + batRatio * 270));

      // Weather Temp
      const forecast = weather.getForecast();
      if (forecast && forecast.forecastData && forecast.forecastData.data && forecast.forecastData.data.length > 0) {
        const today = forecast.forecastData.data[0];
        const high = today.high;
        const low = today.low;
        const curTemp = (forecast.cityName && typeof today.high === 'number') ? high : high;
        tempText.setProperty(prop.TEXT, `${curTemp}°`);
        if (typeof low === 'number' && typeof high === 'number') {
          tempRangeText.setProperty(prop.TEXT, `${low}°  ${high}°`);
          // Map temperature roughly across -5°C to 40°C for arc fill
          const tRatio = Math.max(0.08, Math.min((curTemp + 5) / 45, 1));
          tempArc.setProperty(prop.END_ANGLE, Math.round(-135 + tRatio * 270));
        }
      }
    };

    updateAll();
    time.onPerMinute(() => updateAll());
  }
});