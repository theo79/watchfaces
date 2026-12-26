import { createWidget, widget, align, prop } from '@zos/ui';
import { Time, Battery, Step, Weather } from '@zos/sensor';

const WHITE = 0xFFFFFF;
const MUTED = 0x9CA3AF;
const STEP_COLOR = 0x34D399;   // Mint green
const BAT_COLOR = 0x38BDF8;    // Electric cyan-blue
const TEMP_COLOR = 0xFB923C;   // Warm amber-orange

const DIGIT_ARRAY = [
  'digits/0.png', 'digits/1.png', 'digits/2.png', 'digits/3.png', 'digits/4.png',
  'digits/5.png', 'digits/6.png', 'digits/7.png', 'digits/8.png', 'digits/9.png'
];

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

    // 3. Native Firmware Time (HH:MM) — never freezes when off-wrist or asleep
    createWidget(widget.IMG_TIME, {
      hour_zero: 1,
      hour_startX: 20,
      hour_startY: 76,
      hour_array: DIGIT_ARRAY,
      hour_space: 4,
      hour_align: align.LEFT,

      minute_zero: 1,
      minute_startX: 214,
      minute_startY: 76,
      minute_array: DIGIT_ARRAY,
      minute_space: 4,
      minute_align: align.LEFT
    });

    createWidget(widget.IMG, {
      x: 180,
      y: 76,
      w: 30,
      h: 190,
      src: 'digits/colon.png'
    });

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
      if (val >= 1000) return `${(val / 1000).toFixed(1)}k`;
      return String(val);
    };

    const updateStats = () => {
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
        tempText.setProperty(prop.TEXT, `${high}°`);
        if (typeof low === 'number' && typeof high === 'number') {
          tempRangeText.setProperty(prop.TEXT, `${low}°  ${high}°`);
          const tRatio = Math.max(0.08, Math.min((high + 5) / 45, 1));
          tempArc.setProperty(prop.END_ANGLE, Math.round(-135 + tRatio * 270));
        }
      }
    };

    updateStats();
    time.onPerMinute(() => updateStats());

    // Force immediate refresh every time the screen wakes up
    createWidget(widget.WIDGET_DELEGATE, {
      resume_call: () => {
        updateStats();
      }
    });
  }
});