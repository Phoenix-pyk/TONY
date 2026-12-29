# TONY

TONY is a home AI inspired by Jarvis, built block by block on a Raspberry Pi 5 running Home Assistant OS.

Generic assistants read you the weather. TONY should tell you what to do about it: leave the umbrella, take the raincoat.

## Status

Early build. The design is settled and the first skill, the weather briefing, is being written.

- [x] Home Assistant OS running on the Pi
- [x] Design: one script per skill, all returning the same JSON shape
- [ ] `weather.py`: fetch the forecast, find the highlights, decide the advice
- [ ] Trigger it in Home Assistant by typing "weather briefing"
- [ ] Narrator: turn the JSON into a natural reply
- [ ] Voice in and out
- [ ] More skills

## How it will work

```
"weather briefing"
  -> Home Assistant automation
  -> shell command
  -> skills/weather.py
  -> JSON
  -> narrator
  -> reply
```

## Design decisions

- **One self-contained script per skill.** A new skill doesn't change the ones that already work.
- **One JSON shape for every skill.** The narrator doesn't need to know which skill it is reading.
- **The script decides, the narrator talks.** Facts and advice come from plain code that can be tested.

## Configuration

Settings such as location live in `config.json`, which Git ignores.
