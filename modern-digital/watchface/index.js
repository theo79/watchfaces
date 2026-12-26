import { createWidget, widget, align, text_style, prop, data_type } from '@zos/ui'
import { Time, Step, HeartRate, Battery } from '@zos/sensor'

const GOLD = 0xd8b467
const WHITE = 0xffffff
const DIM = 0x333333
const RED = 0xd9483b
const DAYS = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']
const MONTHS = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC']

const pad = (n) => (n < 10 ? `0${n}` : `${n}`)

WatchFace({
  build() {
    // Pure black AMOLED background
    createWidget(widget.FILL_RECT, {
      x: 0, y: 0, w: 390, h: 450, color: 0x000000
    })

    // --- TOP ROW (Y: 20..110) ---
    // 1. Left: Temp Gauge (Native System Weather)
    createWidget(widget.ARC, {
      x: 25, y: 20, w: 94, h: 94,
      start_angle: -210, end_angle: 30, line_width: 7, color: DIM
    })
    createWidget(widget.ARC, {
      x: 25, y: 20, w: 94, h: 94,
      start_angle: -210, end_angle: -20, line_width: 7, color: GOLD
    })
    createWidget(widget.TEXT_FONT, {
      x: 25, y: 45, w: 94, h: 40,
      color: WHITE, text_size: 28, align_h: align.CENTER_H,
      type: data_type.WEATHER_CURRENT,
      unit_type: 1
    })
    createWidget(widget.TEXT, {
      x: 25, y: 82, w: 94, h: 24,
      color: GOLD, text_size: 16, align_h: align.CENTER_H, text: 'TEMP'
    })

    // 2. Center: Date (Day / Num / Month)
    const dayText = createWidget(widget.TEXT, {
      x: 145, y: 20, w: 100, h: 24,
      color: GOLD, text_size: 18, align_h: align.CENTER_H, text: 'THU'
    })
    const dateText = createWidget(widget.TEXT, {
      x: 145, y: 44, w: 100, h: 44,
      color: WHITE, text_size: 38, align_h: align.CENTER_H, text: '24'
    })
    const monthText = createWidget(widget.TEXT, {
      x: 145, y: 88, w: 100, h: 24,
      color: GOLD, text_size: 18, align_h: align.CENTER_H, text: 'DEC'
    })

    // 3. Right: Steps Gauge
    createWidget(widget.ARC, {
      x: 271, y: 20, w: 94, h: 94,
      start_angle: -210, end_angle: 30, line_width: 7, color: DIM
    })
    const stepArc = createWidget(widget.ARC, {
      x: 271, y: 20, w: 94, h: 94,
      start_angle: -210, end_angle: -210, line_width: 7, color: GOLD
    })
    const stepText = createWidget(widget.TEXT, {
      x: 271, y: 48, w: 94, h: 36,
      color: WHITE, text_size: 22, align_h: align.CENTER_H, text: '0'
    })
    createWidget(widget.TEXT, {
      x: 271, y: 82, w: 94, h: 24,
      color: GOLD, text_size: 15, align_h: align.CENTER_H, text: 'STEPS'
    })

    // --- CENTER: BIG DIGITAL TIME (Y: 145..295) ---
    const hmText = createWidget(widget.TEXT, {
      x: 10, y: 150, w: 265, h: 140,
      color: WHITE, text_size: 104, align_h: align.RIGHT, align_v: align.CENTER_V,
      text_style: text_style.NONE, text: '10:42'
    })
    const secText = createWidget(widget.TEXT, {
      x: 278, y: 175, w: 102, h: 110,
      color: GOLD, text_size: 72, align_h: align.LEFT, align_v: align.CENTER_V,
      text_style: text_style.NONE, text: ':35'
    })

    // --- BOTTOM ROW (Y: 325..420) ---
    // 1. Left: Heart Rate
    createWidget(widget.ARC, {
      x: 25, y: 325, w: 94, h: 94,
      start_angle: -210, end_angle: 30, line_width: 7, color: DIM
    })
    createWidget(widget.ARC, {
      x: 25, y: 325, w: 94, h: 94,
      start_angle: -210, end_angle: -40, line_width: 7, color: RED
    })
    const hrText = createWidget(widget.TEXT, {
      x: 25, y: 348, w: 94, h: 38,
      color: WHITE, text_size: 28, align_h: align.CENTER_H, text: '--'
    })
    createWidget(widget.TEXT, {
      x: 25, y: 384, w: 94, h: 22,
      color: RED, text_size: 16, align_h: align.CENTER_H, text: 'BPM'
    })

    // 2. Center: Battery %
    createWidget(widget.ARC, {
      x: 148, y: 325, w: 94, h: 94,
      start_angle: 0, end_angle: 360, line_width: 7, color: DIM
    })
    const batArc = createWidget(widget.ARC, {
      x: 148, y: 325, w: 94, h: 94,
      start_angle: -90, end_angle: -90, line_width: 7, color: GOLD
    })
    const batText = createWidget(widget.TEXT, {
      x: 148, y: 356, w: 94, h: 34,
      color: WHITE, text_size: 26, align_h: align.CENTER_H, text: '--%'
    })

    // 3. Right: Distance (KM)
    createWidget(widget.ARC, {
      x: 271, y: 325, w: 94, h: 94,
      start_angle: -210, end_angle: 30, line_width: 7, color: DIM
    })
    createWidget(widget.ARC, {
      x: 271, y: 325, w: 94, h: 94,
      start_angle: -210, end_angle: -60, line_width: 7, color: GOLD
    })
    const distText = createWidget(widget.TEXT, {
      x: 271, y: 348, w: 94, h: 38,
      color: WHITE, text_size: 26, align_h: align.CENTER_H, text: '0.0'
    })
    createWidget(widget.TEXT, {
      x: 271, y: 384, w: 94, h: 22,
      color: GOLD, text_size: 16, align_h: align.CENTER_H, text: 'KM'
    })

    // --- SENSORS & UPDATES ---
    const time = new Time()
    const step = new Step()
    const hr = new HeartRate()
    const battery = new Battery()

    const updateTime = () => {
      hmText.setProperty(prop.TEXT, `${pad(time.getHours())}:${pad(time.getMinutes())}`)
      secText.setProperty(prop.TEXT, `:${pad(time.getSeconds())}`)
      dayText.setProperty(prop.TEXT, DAYS[time.getDay() % 7])
      dateText.setProperty(prop.TEXT, `${time.getDate()}`)
      monthText.setProperty(prop.TEXT, MONTHS[(time.getMonth() - 1) % 12])
    }

    const updateMetrics = () => {
      // Steps + Arc (goal default 8000 if 0)
      const s = step.getCurrent() || 0
      const target = step.getTarget() || 8000
      const pct = Math.min(s / target, 1)
      stepText.setProperty(prop.TEXT, `${s}`)
      stepArc.setProperty(prop.END_ANGLE, Math.round(-210 + pct * 240))

      // Estimate KM from steps
      distText.setProperty(prop.TEXT, (s * 0.00075).toFixed(1))

      // Heart Rate
      const bpm = hr.getLast() || hr.getCurrent() || 0
      hrText.setProperty(prop.TEXT, bpm > 0 ? `${bpm}` : '--')

      // Battery
      const b = battery.getCurrent() || 0
      batText.setProperty(prop.TEXT, `${b}%`)
      batArc.setProperty(prop.END_ANGLE, Math.round(-90 + (b / 100) * 360))
    }

    updateTime()
    updateMetrics()

    // Refresh every second for the live clock
    time.onPerMinute(() => updateMetrics())
    let secTimer = null;
    const startTimer = () => {
      if (!secTimer) {
        secTimer = setInterval(() => updateTime(), 1000);
      }
    };
    const stopTimer = () => {
      if (secTimer) {
        clearInterval(secTimer);
        secTimer = null;
      }
    };
    startTimer();

    createWidget(widget.WIDGET_DELEGATE, {
      resume_call: () => {
        updateTime();
        updateMetrics();
        startTimer();
      },
      pause_call: () => {
        stopTimer();
      }
    });
    step.onChange(() => updateMetrics())
    hr.onCurrentChange(() => updateMetrics())
    battery.onChange(() => updateMetrics())
  }
})
