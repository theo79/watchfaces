import { createWidget, widget, align, prop, data_type } from '@zos/ui'
import { Time, Step, Battery } from '@zos/sensor'

const LUME = 0xecf4ec
const MUTED = 0xa5afa9
const DARK = 0x181a1c
const RED = 0xd93829
const DAYS = ['SUN', 'MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT']

WatchFace({
  build() {
    // 1. Dial background
    createWidget(widget.IMG, {
      x: 0, y: 0, src: 'bg.png'
    })

    // 2. Bigger Day & Date Window at 3 o'clock (Sunday turns red)
    const dayText = createWidget(widget.TEXT, {
      x: 214, y: 211, w: 56, h: 28,
      color: DARK, text_size: 20, align_h: align.CENTER_H, text: 'MON'
    })
    const dateText = createWidget(widget.TEXT, {
      x: 270, y: 210, w: 34, h: 30,
      color: DARK, text_size: 22, align_h: align.CENTER_H, text: '7'
    })

    // 3. Left-Down: Live Temp (Top) + Battery (Bottom) — shifted right
    createWidget(widget.TEXT_FONT, {
      x: 102, y: 266, w: 84, h: 30,
      color: LUME, text_size: 23, align_h: align.CENTER_H,
      type: data_type.WEATHER_CURRENT,
      unit_type: 1
    })
    const batText = createWidget(widget.TEXT, {
      x: 102, y: 300, w: 84, h: 28,
      color: MUTED, text_size: 20, align_h: align.CENTER_H, text: '--%'
    })

    // 4. Right-Down: Steps
    const stepText = createWidget(widget.TEXT, {
      x: 222, y: 274, w: 76, h: 28,
      color: LUME, text_size: 21, align_h: align.CENTER_H, text: '0'
    })
    createWidget(widget.TEXT, {
      x: 222, y: 302, w: 76, h: 18,
      color: MUTED, text_size: 12, align_h: align.CENTER_H, text: 'STEPS'
    })

    // 5. Native Analog Sword Hands
    createWidget(widget.TIME_POINTER, {
      hour_centerX: 195, hour_centerY: 225,
      hour_posX: 12, hour_posY: 100,
      hour_path: 'hour.png',
      minute_centerX: 195, minute_centerY: 225,
      minute_posX: 10, minute_posY: 145,
      minute_path: 'minute.png',
      second_centerX: 195, second_centerY: 225,
      second_posX: 7, second_posY: 162,
      second_path: 'second.png'
    })

    // --- SENSORS & UPDATES ---
    const time = new Time()
    const step = new Step()
    const battery = new Battery()

    const updateAll = () => {
      const dayIdx = time.getDay() % 7
      dayText.setProperty(prop.TEXT, DAYS[dayIdx])
      dayText.setProperty(prop.COLOR, dayIdx === 0 ? RED : DARK)
      dateText.setProperty(prop.TEXT, `${time.getDate()}`)

      const b = battery.getCurrent() || 0
      batText.setProperty(prop.TEXT, `${b}%`)

      const s = step.getCurrent() || 0
      stepText.setProperty(prop.TEXT, s >= 1000 ? `${(s / 1000).toFixed(1)}k` : `${s}`)
    }

    updateAll()
    time.onPerMinute(() => updateAll())
    step.onChange(() => updateAll())
    battery.onChange(() => updateAll())
  }
})
