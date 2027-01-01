import { createWidget, widget, align, prop, event, data_type } from '@zos/ui';
import { Time, Battery, Step, Weather } from '@zos/sensor';

const WHITE = 0xF5F6F8;
const MUTED = 0x8A8E96;
const ORANGE = 0xF27D3B;
const BAT_ON = 0xE8EAEF;
const BAT_OFF = 0x3A3D42;

const WEEKDAYS = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
const MONTHS = [
  'JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY', 'JUNE',
  'JULY', 'AUGUST', 'SEPTEMBER', 'OCTOBER', 'NOVEMBER', 'DECEMBER'
];

// Map Zepp weather index to our 6 dot-matrix icons (0=sun, 1=partly, 2=cloud, 3=rain, 4=snow, 5=storm)
function mapWeatherIcon(idx) {
  if (idx === 0 || idx === 1) return 'weather/0.png';
  if (idx === 2 || idx === 3) return 'weather/1.png';
  if (idx === 4 || idx === 5 || idx === 6 || idx === 19 || idx === 20) return 'weather/2.png';
  if ((idx >= 7 && idx <= 12) || idx === 18) return 'weather/3.png';
  if (idx >= 13 && idx <= 17) return 'weather/4.png';
  if (idx >= 21 && idx <= 25) return 'weather/5.png';
  return 'weather/1.png';
}

WatchFace({
  build() {
    // 1. Static Dial Background (390x450)
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      src: 'bg.png'
    });

    // 2. Top 12 o'clock Subdial: Date & Day (Center: 195, 102)
    const dayNumText = createWidget(widget.TEXT, {
      x: 155, y: 44, w: 80, h: 42,
      color: WHITE, text_size: 36,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: '1'
    });

    const weekText = createWidget(widget.TEXT, {
      x: 155, y: 86, w: 80, h: 32,
      color: WHITE, text_size: 24,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: 'FRI'
    });

    // 3. Left 9 o'clock: 5-Bar Battery Gauge + Percentage
    const batSegs = [];
    for (let i = 0; i < 5; i++) {
      batSegs.push(
        createWidget(widget.FILL_RECT, {
          x: 16 + i * 12,
          y: 204,
          w: 9,
          h: 12,
          radius: 1,
          color: BAT_OFF
        })
      );
    }

    const batText = createWidget(widget.TEXT, {
      x: 12, y: 220, w: 68, h: 30,
      color: WHITE, text_size: 24,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: '85'
    });

    // 4. Right 3 o'clock: Steps Count
    const stepsText = createWidget(widget.TEXT, {
      x: 300, y: 218, w: 82, h: 32,
      color: WHITE, text_size: 24,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: '4210'
    });

    // 5. Bottom 6 o'clock Smaller Subdial: Weather Icon + Temp (Center: 195, 346)
    const weatherIcon = createWidget(widget.IMG, {
      x: 173, y: 329, w: 44, h: 34,
      src: 'weather/1.png'
    });

    const tempText = createWidget(widget.TEXT, {
      x: 155, y: 364, w: 80, h: 34,
      color: WHITE, text_size: 26,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: '--°'
    });

    // 6. Native Firmware Analog Hands (Center: 195, 225)
    createWidget(widget.TIME_POINTER, {
      hour_centerX: 195,
      hour_centerY: 225,
      hour_posX: 10,
      hour_posY: 96,
      hour_path: 'hand_hour.png',

      minute_centerX: 195,
      minute_centerY: 225,
      minute_posX: 8,
      minute_posY: 146,
      minute_path: 'hand_minute.png',

      second_centerX: 195,
      second_centerY: 225,
      second_posX: 6,
      second_posY: 148,
      second_path: 'hand_second.png',
      fresh_frequency: 25
    });

    // 7. Interactive Native Tap Zones (placed above hands)
    // Right: Steps -> Activity App
    createWidget(widget.IMG_CLICK, {
      x: 292, y: 185, w: 94, h: 80,
      type: data_type.STEP
    });

    // Bottom: Weather -> Weather App
    createWidget(widget.IMG_CLICK, {
      x: 145, y: 316, w: 100, h: 100,
      type: data_type.WEATHER
    });

    // Left: Battery -> Battery Settings
    createWidget(widget.IMG_CLICK, {
      x: 6, y: 185, w: 84, h: 80,
      type: data_type.BATTERY
    });

    // Top: Date -> Toggle Mini Monthly Calendar Overlay
    const dateTapZone = createWidget(widget.FILL_RECT, {
      x: 135, y: 28, w: 120, h: 116,
      color: 0x000000,
      alpha: 0
    });

    // 8. Built-In Mini Monthly Calendar Overlay (GROUP, hidden by default)
    const calGroup = createWidget(widget.GROUP, {
      x: 0, y: 0, w: 390, h: 450
    });

    // Full-screen dim backdrop
    calGroup.createWidget(widget.FILL_RECT, {
      x: 0, y: 0, w: 390, h: 450,
      color: 0x000000, alpha: 225
    });

    // Calendar card container
    calGroup.createWidget(widget.FILL_RECT, {
      x: 18, y: 48, w: 354, h: 354,
      radius: 22, color: 0x111316
    });
    calGroup.createWidget(widget.STROKE_RECT, {
      x: 18, y: 48, w: 354, h: 354,
      radius: 22, line_width: 2, color: 0x2C3038
    });

    // Month + Year Title
    const calTitle = calGroup.createWidget(widget.TEXT, {
      x: 30, y: 62, w: 330, h: 36,
      color: WHITE, text_size: 24,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: 'JANUARY 2027'
    });

    // Orange accent divider
    calGroup.createWidget(widget.FILL_RECT, {
      x: 38, y: 102, w: 314, h: 2, color: ORANGE
    });

    // Weekday headers (M T W T F S S)
    const hdrDays = ['M', 'T', 'W', 'T', 'F', 'S', 'S'];
    for (let c = 0; c < 7; c++) {
      calGroup.createWidget(widget.TEXT, {
        x: 32 + c * 46, y: 112, w: 44, h: 26,
        color: c >= 5 ? ORANGE : MUTED,
        text_size: 18,
        align_h: align.CENTER_H, align_v: align.CENTER_V,
        text: hdrDays[c]
      });
    }

    // Highlight pill for today's date
    const todayPill = calGroup.createWidget(widget.FILL_RECT, {
      x: 36, y: 144, w: 36, h: 34,
      radius: 10, color: ORANGE
    });

    // 6x7 Calendar Day Cells
    const calCells = [];
    for (let r = 0; r < 6; r++) {
      for (let c = 0; c < 7; c++) {
        calCells.push(
          calGroup.createWidget(widget.TEXT, {
            x: 32 + c * 46,
            y: 144 + r * 38,
            w: 44,
            h: 34,
            color: WHITE,
            text_size: 20,
            align_h: align.CENTER_H,
            align_v: align.CENTER_V,
            text: ''
          })
        );
      }
    }

    // Footer hint
    calGroup.createWidget(widget.TEXT, {
      x: 30, y: 372, w: 330, h: 22,
      color: MUTED, text_size: 15,
      align_h: align.CENTER_H, align_v: align.CENTER_V,
      text: 'TAP ANYWHERE TO CLOSE'
    });

    // Full-screen invisible close button on top of the calendar
    const calCloseZone = calGroup.createWidget(widget.FILL_RECT, {
      x: 0, y: 0, w: 390, h: 450,
      color: 0x000000, alpha: 0
    });

    let calVisible = false;
    calGroup.setProperty(prop.VISIBLE, false);

    // --- Sensors & Update Logic ---
    const time = new Time();
    const battery = new Battery();
    const step = new Step();
    const weather = new Weather();

    const updateCalendar = () => {
      const year = time.getFullYear();
      const month = time.getMonth(); // 1..12
      const today = time.getDate();

      calTitle.setProperty(prop.TEXT, `${MONTHS[(month - 1) % 12]} ${year}`);

      // JS Date: month is 0-indexed; convert Sunday=0..Saturday=6 -> Monday=0..Sunday=6
      const firstJsDay = new Date(year, month - 1, 1).getDay();
      const startCol = (firstJsDay + 6) % 7;
      const daysInMonth = new Date(year, month, 0).getDate();

      for (let i = 0; i < 42; i++) {
        const dayNum = i - startCol + 1;
        if (dayNum >= 1 && dayNum <= daysInMonth) {
          calCells[i].setProperty(prop.TEXT, String(dayNum));
          const isToday = dayNum === today;
          calCells[i].setProperty(prop.COLOR, isToday ? 0x000000 : WHITE);
          if (isToday) {
            const r = Math.floor(i / 7);
            const c = i % 7;
            todayPill.setProperty(prop.X, 36 + c * 46);
            todayPill.setProperty(prop.Y, 144 + r * 38);
          }
        } else {
          calCells[i].setProperty(prop.TEXT, '');
        }
      }
    };

    const setCalendarVisible = (show) => {
      calVisible = show;
      if (show) updateCalendar();
      calGroup.setProperty(prop.VISIBLE, show);
    };

    dateTapZone.addEventListener(event.CLICK_UP, () => {
      setCalendarVisible(!calVisible);
    });

    calCloseZone.addEventListener(event.CLICK_UP, () => {
      setCalendarVisible(false);
    });

    const updateStats = () => {
      // Date
      dayNumText.setProperty(prop.TEXT, String(time.getDate()));
      weekText.setProperty(prop.TEXT, WEEKDAYS[(time.getDay() || 1) - 1] || 'MON');

      // Battery (5 segments + number)
      const batVal = battery.getCurrent();
      const lit = Math.ceil((batVal / 100) * 5);
      for (let i = 0; i < 5; i++) {
        batSegs[i].setProperty(prop.COLOR, i < lit ? BAT_ON : BAT_OFF);
      }
      batText.setProperty(prop.TEXT, String(batVal));

      // Steps
      stepsText.setProperty(prop.TEXT, String(step.getCurrent() || 0));

      // Weather
      const forecast = weather.getForecast();
      if (forecast && forecast.forecastData && forecast.forecastData.data && forecast.forecastData.data.length > 0) {
        const todayW = forecast.forecastData.data[0];
        tempText.setProperty(prop.TEXT, `${todayW.high}°`);
        if (typeof todayW.index === 'number') {
          weatherIcon.setProperty(prop.SRC, mapWeatherIcon(todayW.index));
        }
      }
    };

    updateStats();
    time.onPerMinute(() => updateStats());

    // Refresh stats on wake & auto-close calendar overlay on screen off
    createWidget(widget.WIDGET_DELEGATE, {
      resume_call: () => {
        updateStats();
      },
      pause_call: () => {
        if (calVisible) setCalendarVisible(false);
      }
    });
  }
});
