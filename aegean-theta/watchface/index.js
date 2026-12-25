import { createWidget, widget, align, prop } from '@zos/ui';
import { Time, Battery, Step, Weather } from '@zos/sensor';

WatchFace({
  build() {
    // 1. Background Dial (390x450)
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      src: 'bg.png'
    });

    // 2. Left Sub-dial: Weather & Battery (Center: 92, 225)
    const tempText = createWidget(widget.TEXT, {
      x: 42,
      y: 184,
      w: 100,
      h: 28,
      color: 0x111111,
      text_size: 22,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '--°C'
    });

    const batteryText = createWidget(widget.TEXT, {
      x: 42,
      y: 238,
      w: 100,
      h: 26,
      color: 0x111111,
      text_size: 20,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '--%'
    });

    const batteryHand = createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      pos_x: 86,
      pos_y: 175,
      center_x: 92,
      center_y: 225,
      src: 'sub_hand.png',
      angle: 0
    });

    // 3. Right Sub-dial: Steps (Center: 298, 225)
    const stepText = createWidget(widget.TEXT, {
      x: 248,
      y: 184,
      w: 100,
      h: 28,
      color: 0x111111,
      text_size: 22,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '0'
    });

    const stepHand = createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      pos_x: 292,
      pos_y: 175,
      center_x: 298,
      center_y: 225,
      src: 'sub_hand.png',
      angle: 0
    });

    // 4. Bottom Date Window (Center: 195, 372)
    const weekDays = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
    const weekText = createWidget(widget.TEXT, {
      x: 171,
      y: 348,
      w: 48,
      h: 22,
      color: 0xD32F2F,
      text_size: 16,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: 'SUN'
    });

    const dayText = createWidget(widget.TEXT, {
      x: 171,
      y: 370,
      w: 48,
      h: 28,
      color: 0x111111,
      text_size: 24,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '25'
    });

    // 5. Main Analog Hands (Pivot: 195, 225)
    createWidget(widget.TIME_POINTER, {
      hour_centerX: 195,
      hour_centerY: 225,
      hour_posX: 12,
      hour_posY: 115,
      hour_path: 'hand_hour.png',

      minute_centerX: 195,
      minute_centerY: 225,
      minute_posX: 10,
      minute_posY: 160,
      minute_path: 'hand_minute.png',

      second_centerX: 195,
      second_centerY: 225,
      second_posX: 8,
      second_posY: 175,
      second_path: 'hand_second.png',
      fresh_frequency: 25
    });

    // --- Sensor Updates ---
    const time = new Time();
    const battery = new Battery();
    const step = new Step();
    const weather = new Weather();

    const updateData = () => {
      const day = time.getDate();
      const week = time.getDay();
      weekText.setProperty(prop.TEXT, weekDays[week - 1] || 'SUN');
      dayText.setProperty(prop.TEXT, String(day));

      const batVal = battery.getCurrent();
      batteryText.setProperty(prop.TEXT, `${batVal}%`);
      batteryHand.setProperty(prop.ANGLE, Math.round((batVal / 100) * 360));

      const curSteps = step.getCurrent();
      const targetSteps = step.getTarget() || 10000;
      stepText.setProperty(prop.TEXT, String(curSteps));
      const stepRatio = Math.min(curSteps / targetSteps, 1);
      stepHand.setProperty(prop.ANGLE, Math.round(stepRatio * 360));

      const forecast = weather.getForecast();
      if (forecast && forecast.forecastData && forecast.forecastData.data.length > 0) {
        tempText.setProperty(prop.TEXT, `${forecast.forecastData.data[0].high}°C`);
      }
    };

    updateData();
    time.onPerMinute(() => updateData());
  }
});
