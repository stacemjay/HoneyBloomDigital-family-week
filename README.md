# Honey Bloom Family Week Organizer

Free AI skills that turn a messy pile of family plans, school notes, and meal ideas into one clear week.

Made by **Honey Bloom Digital** and shared through **Substack Field Notes** (@stacemjay).

Works with **Claude Code, ChatGPT Codex, or Grok Bot**. You can also paste a skill into a regular chat on your phone.

## The problem this solves

The family calendar is in one place, school notes are in a backpack, meal ideas are in someone's head, and the chores are a running argument. This toolkit gives your AI assistant a saved set of instructions for each of those jobs, so you can paste in what you have and get back one organized plan.

A "skill" here is just a text file of instructions. There is nothing to install, no account to connect, and no code to run.

## 3-step setup

**1. Open your AI assistant.**
Claude Code, ChatGPT Codex, or Grok Bot.

**2. Send this message:**

```
Set up Honey Bloom's family week organizer from https://github.com/stacemjay/HoneyBloomDigital-family-week
```

Your assistant reads the skill folders and saves them where it keeps skills.

**3. Say what you need:**

```
Help me plan my family's week.
```

Then paste in your notes, texts, emails, or a quick brain dump. Messy is fine.

> The link above is a placeholder until the repo is published. If you are reviewing this locally, tell your assistant: "Read the skills in the honeybloom-family-week folder."

### Using a chat app on your phone

No setup needed. Open the skill you want, copy everything below the top section between the `---` lines, paste it into your chat, and then paste your notes underneath. See [copy-paste/README.md](copy-paste/README.md).

## The five skills

| Skill | What it solves | Folder |
| --- | --- | --- |
| **Sunday family reset** | Sunday night feels like a scramble. Get one page with the week's schedule, who is driving, meals, and the top things to handle. | [skills/sunday-family-reset](skills/sunday-family-reset/SKILL.md) |
| **Meal plan and grocery list** | "What's for dinner?" every night. Plan the week's meals around what you already have and get a grocery list sorted by store section. | [skills/meal-plan-and-grocery-list](skills/meal-plan-and-grocery-list/SKILL.md) |
| **School notes into dates and tasks** | Flyers, emails, and permission slips pile up. Pull out every date, deadline, form, and payment, and see what is due first. | [skills/school-notes-into-dates-and-tasks](skills/school-notes-into-dates-and-tasks/SKILL.md) |
| **Chore splitter** | Chores land on the same person. Split household chores and errands fairly across the people in your home, based on ages and schedules you share. | [skills/chore-splitter](skills/chore-splitter/SKILL.md) |
| **Moving checklist** | A move has a hundred small steps. Get a week-by-week checklist from the day you know you're moving to the first week in the new place. | [skills/moving-checklist](skills/moving-checklist/SKILL.md) |

Start with the **Sunday family reset**. It can point you to the other skills when you need them.

## Before and after

All names and details below are **example data**. Full files are in [examples/](examples/).

**Before:** a Sunday brain dump

```
ok sunday again. Mon dentist for Maya 8:15 need to leave by 7:45. Tue soccer both kids 5:30 different fields??
Wed early release 1:10. Thu picture day Leo, library books due. Fri Maya field trip permission slip due??
need milk eggs bread. Leo doesn't eat mushrooms. Sat birthday party for Ava 2pm gift??
laundry mountain. grandma coming sunday dinner.
```

**After:** the Sunday family reset (shortened)

```
THIS WEEK AT A GLANCE
Mon  Leave by 7:45 for Maya's dentist at 8:15
Tue  Soccer 5:30, both kids, different fields. Who drives whom?
Wed  Early release 1:10. Who picks up?
Thu  Picture day (Leo). Library books due.
Fri  Maya's field trip permission slip due? Check the date on the slip.
Sat  Ava's birthday party, 2:00. Gift?
Sun  Grandma coming for dinner.

NEEDS A QUICK CHECK
- Permission slip due date
- Tuesday soccer rides
- Wednesday pickup

GROCERY REMINDER
Milk, eggs, bread. No mushrooms for Leo.
```

## Good to know

- **You stay in charge.** The skills organize what you give them. They do not send messages, change your calendar, or buy anything.
- **Check the dates.** If a note is unclear, the skill marks it "needs a quick check" instead of guessing.
- **Keep private details out.** First names are enough. Leave out account numbers, full addresses, and medical details you don't want to share.
- **Food, health, and money.** Meal plans follow your family's own preferences and allergies. The skills organize information and help you prepare questions. They do not give medical, nutrition, or financial advice.

## Folder guide

```
honeybloom-family-week/
├── README.md
├── LICENSE
├── skills/          the five skills, one folder each
├── examples/        sample inputs and outputs (example data)
├── copy-paste/      versions to paste into a phone chat
└── launch-kit/      promo drafts for Honey Bloom Digital, not part of the toolkit
```

## License

MIT License. Free to use, share, and adapt. See [LICENSE](LICENSE).

---

Made with care by Honey Bloom Digital. More plain-English AI help for everyday life on Substack Field Notes: [substack.com/@stacemjay](https://substack.com/@stacemjay).
