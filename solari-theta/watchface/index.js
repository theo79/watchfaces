import { createWidget, widget, align, prop } from '@zos/ui';
import { Time, Battery, Step, Weather, HeartRate } from '@zos/sensor';

const CREAM = 0xE6E0CE;
const SEAM_COLOR = 0x101112;
const BAT_ON = 0xD84A2F;
const BAT_OFF = 0x26282A;

WatchFace({
  build() {
    // 1. Static Split-Flap Housing & Labels (390x450)
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      src: 'bg.png'
    });

    // 2. Top-Right Seconds Split-Flap Tiles (2 digits)
    const secTiles = [
      createWidget(widget.TEXT, {
        x: 298, y: 17, w: 34, h: 52,
        color: CREAM, text_size: 36,
        align_h: align.CENTER_H, align_v: align.CENTER_V, text: '0'
      }),
      createWidget(widget.TEXT, {
        x: 334, y: 17, w: 34, h: 52,
        color: CREAM, text_size: 36,
        align_h: align.CENTER_H, align_v: align.CENTER_V, text: '0'
      })
    ];
    createWidget(widget.FILL_RECT, { x: 299, y: 42, w: 32, h: 2, color: SEAM_COLOR });
    createWidget(widget.FILL_RECT, { x: 335, y: 42, w: 32, h: 2, color: SEAM_COLOR });

    // 3. Main Time Split-Flap Tiles (HH : MM)
    const timeX = [18, 100, 214, 296];
    const timeDigits = timeX.map((tx) =>
      createWidget(widget.TEXT, {
        x: tx, y: 76, w: 76, h: 148,
        color: CREAM, text_size: 112,
        align_h: align.CENTER_H, align_v: align.CENTER_V, text: '0'
      })
    );
    timeX.forEach((tx) => {
      createWidget(widget.FILL_RECT, { x: tx + 4, y: 150, w: 68, h: 3, color: SEAM_COLOR });
    });

    // 4. Date Split-Flap Row: DAY (3) | DATE (2) | MONTH (3)
    const dateX = [18, 59, 100, 154, 195, 249, 290, 331];
    const dateTiles = dateX.map((dx) =>
      createWidget(widget.TEXT, {
        x: dx, y: 270, w: 38, h: 62,
        color: CREAM, text_size: 40,
        align_h: align.CENTER_H, align_v: align.CENTER_V, text: '-'
      })
    );
    dateX.forEach((dx) => {
      createWidget(widget.FILL_RECT, { x: dx + 2, y: 300, w: 34, h: 2, color: SEAM_COLOR });
    });

    // 5. Bottom Stats Row: TEMP | STEPS | HEART RATE
    const tempText = createWidget(widget.TEXT, {
      x: 20, y: 344, w: 70, h: 42,
      color: CREAM, text_size: 24,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: '--°C'
    });
    createWidget(widget.FILL_RECT, { x: 22, y: 364, w: 66, h: 1, color: SEAM_COLOR });

    const stepsText = createWidget(widget.TEXT, {
      x: 140, y: 344, w: 88, h: 42,
      color: CREAM, text_size: 24,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: '0'
    });
    createWidget(widget.FILL_RECT, { x: 142, y: 364, w: 84, h: 1, color: SEAM_COLOR });

    const hrText = createWidget(widget.TEXT, {
      x: 274, y: 344, w: 60, h: 42,
      color: CREAM, text_size: 25,
      align_h: align.CENTER_H, align_v: align.CENTER_V, text: '--'
    });
    createWidget(widget.FILL_RECT, { x: 276, y: 364, w: 56, h: 1, color: SEAM_COLOR });

    // 6. Bottom Battery Bar (16 segments) + BAT % readout
    const batSegs = [];
    for (let i = 0; i < 16; i++) {
      batSegs.push(
        createWidget(widget.FILL_RECT, {
          x: 23 + i * 14,
          y: 404,
          w: 11,
          h: 16,
          radius: 2,
          color: BAT_OFF
        })
      );
    }

    const batText = createWidget(widget.TEXT, {
      x: 256, y: 398, w: 118, h: 28,
      color: CREAM, text_size: 20,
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

    const updateTime = () => {
      const hh = String(time.getHours()).padStart(2, '0');
      const mm = String(time.getMinutes()).padStart(2, '0');
      const ss = String(time.getSeconds()).padStart(2, '0');

      timeDigits[0].setProperty(prop.TEXT, hh[0]);
      timeDigits[1].setProperty(prop.TEXT, hh[1]);
      timeDigits[2].setProperty(prop.TEXT, mm[0]);
      timeDigits[3].setProperty(prop.TEXT, mm[1]);

      secTiles[0].setProperty(prop.TEXT, ss[0]);
      secTiles[1].setProperty(prop.TEXT, ss[1]);
    };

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
      const litCount = Math.round((batVal / 100) * 16);
      for (let i = 0; i < 16; i++) {
        batSegs[i].setProperty(prop.COLOR, i < litCount ? BAT_ON : BAT_OFF);
      }
      batText.setProperty(prop.TEXT, `BAT • ${batVal}%`);
    };

    const startTimer = () => {
      if (!this.secTimer) {
        this.secTimer = setInterval(() => updateTime(), 1000);
      }
    };

    const stopTimer = () => {
      if (this.secTimer) {
        clearInterval(this.secTimer);
        this.secTimer = null;
      }
    };

    updateTime();
    updateStats();
    startTimer();

    time.onPerMinute(() => updateStats());
    if (heartRate.onCurrentChange) {
      heartRate.onCurrentChange(() => {
        const hr = heartRate.getCurrent();
        if (hr) hrText.setProperty(prop.TEXT, String(hr));
      });
    }

    // Refresh immediately on wake and pause seconds timer when screen turns off
    createWidget(widget.WIDGET_DELEGATE, {
      resume_call: () => {
        updateTime();
        updateStats();
        startTimer();
      },
      pause_call: () => {
        stopTimer();
      }
    });
  },

  onDestroy() {
    if (this.secTimer) {
      clearInterval(this.secTimer);
      this.secTimer = null;
    }
  }
});