import { createWidget, widget, align, prop } from '@zos/ui';
import { Time, Battery, Step, Weather, HeartRate } from '@zos/sensor';

const CREAM = 0xE6E0CE;
const SEAM_COLOR = 0x101112;
const BAT_ON = 0xD84A2F;
const BAT_OFF = 0x26282A;

const BIG_DIGITS = [
  'digits/0.png', 'digits/1.png', 'digits/2.png', 'digits/3.png', 'digits/4.png',
  'digits/5.png', 'digits/6.png', 'digits/7.png', 'digits/8.png', 'digits/9.png'
];

const SEC_DIGITS = [
  'sec_digits/0.png', 'sec_digits/1.png', 'sec_digits/2.png', 'sec_digits/3.png', 'sec_digits/4.png',
  'sec_digits/5.png', 'sec_digits/6.png', 'sec_digits/7.png', 'sec_digits/8.png', 'sec_digits/9.png'
];

WatchFace({
  build() {
    // 1. Static Split-Flap Housing & Labels (480x480 Round)
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 480,
      h: 480,
      src: 'bg.png'
    });

    // 2. Native Firmware Time (HH, MM, and compact SS right next to MM)
    createWidget(widget.IMG_TIME, {
      hour_zero: 1,
      hour_startX: 74,
      hour_startY: 112,
      hour_array: BIG_DIGITS,
      hour_space: 6,
      hour_align: align.LEFT,

      minute_zero: 1,
      minute_startX: 232,
      minute_startY: 112,
      minute_array: BIG_DIGITS,
      minute_space: 6,
      minute_align: align.LEFT,

      second_zero: 1,
      second_startX: 382,
      second_startY: 192,
      second_array: SEC_DIGITS,
      second_space: 3,
      second_align: align.LEFT
    });

    // 3. Date Split-Flap Row: DAY (3) | DATE (2) | MONTH (3)
    const dateX = [64, 105, 146, 199, 240, 293, 334, 375];
    const dateTiles = dateX.map((dx) =>
      createWidget(widget.TEXT, {
        x: dx, y: 278, w: 38, h: 52,
        color: CREAM, text_size: 34,
        align_h: align.CENTER_H, align_v: align.CENTER_V, text: '-'
      })
    );
    dateX.forEach((dx) => {
      createWidget(widget.FILL_RECT, { x: dx + 2, y: 303, w: 34, h: 2, color: SEAM_COLOR });
    });

    // 4. Bottom Stats Row: TEMP | STEPS | HEART RATE
    const tempText = createWidget(widget.TEXT, {
      x: 74, y: 340, w: 66, h: 42,
      color: CREAM, text_size: 22,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: '--°C'
    });
    createWidget(widget.FILL_RECT, { x: 76, y: 360, w: 62, h: 1, color: SEAM_COLOR });

    const stepsText = createWidget(widget.TEXT, {
      x: 184, y: 340, w: 76, h: 42,
      color: CREAM, text_size: 22,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: '0'
    });
    createWidget(widget.FILL_RECT, { x: 186, y: 360, w: 72, h: 1, color: SEAM_COLOR });

    const hrText = createWidget(widget.TEXT, {
      x: 304, y: 340, w: 66, h: 42,
      color: CREAM, text_size: 23,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: '--'
    });
    createWidget(widget.FILL_RECT, { x: 306, y: 360, w: 62, h: 1, color: SEAM_COLOR });

    // 5. Bottom Battery Bar (12 segments) + BAT % readout
    const batSegs = [];
    for (let i = 0; i < 12; i++) {
      batSegs.push(
        createWidget(widget.FILL_RECT, {
          x: 118 + i * 12,
          y: 399,
          w: 9,
          h: 16,
          radius: 2,
          color: BAT_OFF
        })
      );
    }

    const batText = createWidget(widget.TEXT, {
      x: 274, y: 394, w: 92, h: 26,
      color: CREAM, text_size: 17,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: 'BAT • --%'
    });

    // --- Sensors & Live Updates ---
    const time = new Time();
    const battery = new Battery();
    const step = new Step();
    const weather = new Weather();
    const heartRate = new HeartRate();

    const weekDays = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
    const months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];

    const formatSteps = (val) => String(val).replace(/\B(?=(\d{3})+(?!\d))/g, ',');

    const updateStats = () => {
      const wStr = weekDays[(time.getDay() || 1) - 1] || 'MON';
      const dStr = String(time.getDate()).padStart(2, '0');
      const mStr = months[(time.getMonth() || 1) - 1] || 'JAN';
      const fullDate = wStr + dStr + mStr;
      for (let i = 0; i < 8; i++) {
        dateTiles[i].setProperty(prop.TEXT, fullDate[i] || ' ');
      }

      const curSteps = step.getCurrent() || 0;
      stepsText.setProperty(prop.TEXT, formatSteps(curSteps));

      const hr = heartRate.getCurrent() || heartRate.getLast();
      hrText.setProperty(prop.TEXT, hr ? String(hr) : '--');

      const forecast = weather.getForecast();
      if (forecast && forecast.forecastData && forecast.forecastData.data && forecast.forecastData.data.length > 0) {
        tempText.setProperty(prop.TEXT, `${forecast.forecastData.data[0].high}°C`);
      }

      const batVal = battery.getCurrent();
      const litCount = Math.round((batVal / 100) * 12);
      for (let i = 0; i < 12; i++) {
        batSegs[i].setProperty(prop.COLOR, i < litCount ? BAT_ON : BAT_OFF);
      }
      batText.setProperty(prop.TEXT, `BAT • ${batVal}%`);
    };

    updateStats();
    time.onPerMinute(() => updateStats());

    if (heartRate.onCurrentChange) {
      heartRate.onCurrentChange(() => {
        const hr = heartRate.getCurrent();
        if (hr) hrText.setProperty(prop.TEXT, String(hr));
      });
    }

    createWidget(widget.WIDGET_DELEGATE, {
      resume_call: () => {
        updateStats();
      }
    });
  }
});