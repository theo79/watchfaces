import { createWidget, widget, align, prop, anim_status } from '@zos/ui';
import { Time, Battery, Step, Weather } from '@zos/sensor';

WatchFace({
  build() {
    // 1. Static SCADA Background (390x450)
    createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      src: 'bg.png'
    });

    // 2. Wake-up Surge: Live Energy Flow Chevrons (Orange & Blue Grid Lines)
    // Plays 3 surge cycles (~2.5s) on wrist wake-up, then rests to save battery
    createWidget(widget.IMG_ANIM, {
      x: 24,
      y: 120,
      w: 342,
      h: 170,
      anim_path: 'flow',
      anim_prefix: 'flow',
      anim_ext: 'png',
      anim_fps: 8,
      anim_size: 6,
      repeat_count: 3,
      anim_status: anim_status.START,
      display_on_restart: true
    });

    // 3. Continuous Hero Animation: Turbine Generator + Meshing Gear (Bottom Center)
    createWidget(widget.IMG_ANIM, {
      x: 135,
      y: 294,
      w: 120,
      h: 120,
      anim_path: 'turbine',
      anim_prefix: 'turbine',
      anim_ext: 'png',
      anim_fps: 10,
      anim_size: 12,
      repeat_count: 0,
      anim_status: anim_status.START,
      display_on_restart: true
    });

    // 4. Digital Time Readout inside Main Clock (HH:MM:SS)
    const digitalTime = createWidget(widget.TEXT, {
      x: 145,
      y: 148,
      w: 100,
      h: 24,
      color: 0xFF9F1C,
      text_size: 19,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '10:10:36'
    });

    // 5. Left Gauge: Battery (Center: 68, 305)
    const batteryText = createWidget(widget.TEXT, {
      x: 26,
      y: 326,
      w: 84,
      h: 24,
      color: 0xFFB347,
      text_size: 18,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '--%'
    });

    const batteryHand = createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      pos_x: 64,
      pos_y: 269,
      center_x: 68,
      center_y: 305,
      src: 'sub_hand.png',
      angle: -120
    });

    // 6. Right Gauge: Steps (Center: 322, 305)
    const stepText = createWidget(widget.TEXT, {
      x: 280,
      y: 322,
      w: 84,
      h: 22,
      color: 0xFFB347,
      text_size: 17,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: '0'
    });

    const stepHand = createWidget(widget.IMG, {
      x: 0,
      y: 0,
      w: 390,
      h: 450,
      pos_x: 318,
      pos_y: 269,
      center_x: 322,
      center_y: 305,
      src: 'sub_hand.png',
      angle: -120
    });

    // 7. Bottom-Left: Temperature
    const tempText = createWidget(widget.TEXT, {
      x: 18,
      y: 416,
      w: 112,
      h: 24,
      color: 0xFFB347,
      text_size: 17,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: 'TEMP --°C'
    });

    // 8. Bottom-Right: Date
    const dateText = createWidget(widget.TEXT, {
      x: 260,
      y: 416,
      w: 112,
      h: 24,
      color: 0xD8E2EC,
      text_size: 16,
      align_h: align.CENTER_H,
      align_v: align.CENTER_V,
      text: 'FRI DEC 25'
    });

    // 9. Main Analog Hands (Center: 195, 118)
    createWidget(widget.TIME_POINTER, {
      hour_centerX: 195,
      hour_centerY: 118,
      hour_posX: 8,
      hour_posY: 48,
      hour_path: 'hand_hour.png',

      minute_centerX: 195,
      minute_centerY: 118,
      minute_posX: 6,
      minute_posY: 66,
      minute_path: 'hand_minute.png',

      second_centerX: 195,
      second_centerY: 118,
      second_posX: 5,
      second_posY: 74,
      second_path: 'hand_second.png',
      fresh_frequency: 25
    });

    // --- Sensor Updates ---
    const time = new Time();
    const battery = new Battery();
    const step = new Step();
    const weather = new Weather();

    const weekDays = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
    const months = ['JAN', 'FEB', 'MAR', 'APR', 'MAY', 'JUN', 'JUL', 'AUG', 'SEP', 'OCT', 'NOV', 'DEC'];
    const pad2 = (n) => (n < 10 ? `0${n}` : `${n}`);

    const updateDigital = () => {
      digitalTime.setProperty(
        prop.TEXT,
        `${pad2(time.getHours())}:${pad2(time.getMinutes())}:${pad2(time.getSeconds())}`
      );
    };

    const updateSensors = () => {
      const wIdx = (time.getDay() || 1) - 1;
      const mIdx = (time.getMonth() || 1) - 1;
      dateText.setProperty(prop.TEXT, `${weekDays[wIdx] || 'FRI'} ${months[mIdx] || 'DEC'} ${time.getDate()}`);

      const batVal = battery.getCurrent();
      batteryText.setProperty(prop.TEXT, `${batVal}%`);
      batteryHand.setProperty(prop.ANGLE, Math.round(-120 + (batVal / 100) * 240));

      const curSteps = step.getCurrent();
      const targetSteps = step.getTarget() || 10000;
      stepText.setProperty(prop.TEXT, String(curSteps));
      const ratio = Math.min(curSteps / targetSteps, 1);
      stepHand.setProperty(prop.ANGLE, Math.round(-120 + ratio * 240));

      const forecast = weather.getForecast();
      if (forecast && forecast.forecastData && forecast.forecastData.data.length > 0) {
        tempText.setProperty(prop.TEXT, `TEMP ${forecast.forecastData.data[0].high}°C`);
      }
    };

    updateDigital();
    updateSensors();
    time.onPerMinute(() => updateSensors());
    setInterval(() => updateDigital(), 1000);
  }
});
