import { createWidget, widget, align, prop, data_type } from '@zos/ui'
import { Time, Step } from '@zos/sensor'

const WHITE = 0xffffff
const LABEL = 0xd2d7da
const DAYS = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']

WatchFace({
  build() {
    // 1. Dial background
    createWidget(widget.IMG, {
      x: 0, y: 0, src: 'bg.png'
    })

    // 2. Left Subdial: Live Temperature (Native System Weather)
    createWidget(widget.TEXT_FONT, {
      x: 70, y: 184, w: 96, h: 36,
      color: WHITE, text_size: 26, align_h: align.CENTER_H,
      type: data_type.WEATHER_CURRENT,
      unit_type: 1
    })
    createWidget(widget.TEXT, {
      x: 70, y: 222, w: 96, h: 20,
      color: LABEL, text_size: 13, align_h: align.CENTER_H, text: 'TEMP'
    })

    // 3. Right Subdial: Date (Day + Number)
    const dayText = createWidget(widget.TEXT, {
      x: 224, y: 174, w: 96, h: 20,
      color: LABEL, text_size: 14, align_h: align.CENTER_H, text: 'THU'
    })
    const dateText = createWidget(widget.TEXT, {
      x: 224, y: 194, w: 96, h: 34,
      color: WHITE, text_size: 28, align_h: align.CENTER_H, text: '24'
    })
    createWidget(widget.TEXT, {
      x: 224, y: 228, w: 96, h: 18,
      color: LABEL, text_size: 12, align_h: align.CENTER_H, text: 'DATE'
    })

    // 4. Bottom Subdial: Steps
    const stepText = createWidget(widget.TEXT, {
      x: 147, y: 284, w: 96, h: 32,
      color: WHITE, text_size: 22, align_h: align.CENTER_H, text: '0'
    })
    createWidget(widget.TEXT, {
      x: 147, y: 318, w: 96, h: 20,
      color: LABEL, text_size: 13, align_h: align.CENTER_H, text: 'STEPS'
    })

    // 5. Native Analog Hands
    createWidget(widget.TIME_POINTER, {
      hour_centerX: 195, hour_centerY: 225,
      hour_posX: 12, hour_posY: 105,
      hour_path: 'hour.png',
      minute_centerX: 195, minute_centerY: 225,
      minute_posX: 10, minute_posY: 145,
      minute_path: 'minute.png',
      second_centerX: 195, second_centerY: 225,
      second_posX: 7, second_posY: 155,
      second_path: 'second.png'
    })

    // --- SENSORS & UPDATES ---
    const time = new Time()
    const step = new Step()

    const updateAll = () => {
      dayText.setProperty(prop.TEXT, DAYS[time.getDay() % 7])
      dateText.setProperty(prop.TEXT, `${time.getDate()}`)
      const s = step.getCurrent() || 0
      stepText.setProperty(prop.TEXT, s >= 1000 ? `${(s / 1000).toFixed(1)}k` : `${s}`)
    }

    updateAll()
    time.onPerMinute(() => updateAll())
    step.onChange(() => updateAll())
  }
})
