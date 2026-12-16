# Prompts you can copy

Thirty prompts for the moments that come up in every project, grouped by where you are in the work. Each has a one-line note on when to use it.
{: .lede }

## How to use them

Replace anything in [square brackets] with your own details. The wording is tool-neutral. Where a prompt says "read brief.md", a coding agent or editor assistant can open the file itself. In a chat assistant, paste the file's contents in its place.

Most of these prompts say what you want before the assistant starts, tell it when to stop, and ask it to show you something you can check. Copy those habits into prompts of your own. The templates that come with this guide include a prompt card to keep beside you while you work.

## Starting

*Use when you have an idea and no brief yet.*

!!! say "1. Interview me for the brief"
    "I want to build [one sentence about the tool]. Before anything else,
    interview me. Ask one question at a time until you can fill in the
    seven parts of a brief: Purpose, Users, Inputs, Outputs, Rules,
    Not included, Done when. Then write the brief and show it to me."

*Use when you have written a brief and want it tested before any building.*

!!! say "2. Find the holes in my brief"
    "Read brief.md. Do not build anything. List what is unclear, missing
    or contradictory, and ask me the questions you would need answered.
    Tell me if this is too big for a first version and what you would
    leave out."

*Use once per project, to create the file of standing rules.*

!!! say "3. Write the project instructions file"
    "Write a short project instructions file for this project. Include
    these rules: work in small steps, ask before installing or deleting
    anything, never put secrets in code, explain in plain English, and
    stop after each step. Add anything from brief.md that should apply
    in every session."

*Use at the start of every new session on an existing project.*

!!! say "4. Pick up where we left off"
    "Read brief.md, the plan, the project instructions file and the last
    five commit messages. Tell me in five lines where the project stands
    and what the next step is. Do not change anything yet."

## Planning

*Use before any code is written. This is step 2 of the loop.*

!!! say "5. Plan first"
    "Read brief.md. Do not write any code yet. Propose a plan as a
    numbered list of small steps, each ending with something I can run
    or see. Name the language and libraries you would use and why.
    Prefer simple, widely used choices. I am not a developer."

*Use when the assistant has made a choice you do not understand.*

!!! say "6. Show me the options"
    "Give me two or three ways to do [the thing]. For each, tell me what
    it needs in setup, accounts, cost and upkeep, and what can go wrong.
    Recommend one for someone who cannot read the code, and say why."

*Use when a step in the plan looks too large to check in one go.*

!!! say "7. Make the step smaller"
    "Step [number] is too big for me to check. Split it into smaller
    steps, each of which ends with something I can run or see for
    myself."

*Use before accepting a plan for anything that holds data or goes online.*

!!! say "8. What could go wrong"
    "Before we start, list the ways this plan is most likely to go wrong:
    bad input, lost data, security, cost. For each, say which step of
    the plan should guard against it, and add a step if none does."

## Building

*Use for every build step. This is step 3 of the loop.*

!!! say "9. One step only"
    "Do step [number] of the plan and nothing else. Do not start the next
    step. When you finish, tell me exactly how to run it and what I
    should see if it worked."

*Use when the assistant offers or adds something the brief leaves out.*

!!! say "10. Stay inside the brief"
    "That is outside the brief. It is on the Not included list, so leave
    it out and remove anything you added for it. If you think the brief
    is wrong, tell me why and wait for my answer."

*Use at the start of a session with a coding agent that runs commands.*

!!! say "11. Ask before anything risky"
    "Before you run any command that installs, deletes, moves or
    overwrites something, or sends anything outside this project folder,
    show me the command, explain it in one sentence, and wait for my
    yes."

*Use for any step that reads files or accepts typed input.*

!!! say "12. No silent guessing"
    "When the input is not as the brief describes, stop with a clear
    message that names the file and the row. Never guess a value, skip
    a row or fill a gap without telling me. Keep a list of anything
    left out and show it in the output."

*Use after a step has passed its checks. This is step 5 of the loop.*

!!! say "13. Save this step"
    "Show me the output of git status and one line on each changed file.
    If that matches what we just did, tick the step in the plan and
    commit with a message that says what now works."

## Checking

*Use for check 1, Run it yourself.*

!!! say "14. Tell me how to run it"
    "Give me the exact steps to run this myself, starting from opening a
    terminal in the project folder. Tell me what I should see if it
    works, and suggest three things I could try in order to break it."

*Use for check 2, Test it against answers you already know.*

!!! say "15. Compare with known answers"
    "Here are inputs with the answers I know to be right: [paste them].
    Run the program on them and show the actual result beside the
    expected one for each. Do not change the program or my expected
    answers to make them match. Only report the differences."

*Use before you trust anything with real data.*

!!! say "16. Try the awkward cases"
    "Try this with: empty input, a very large input, text where a number
    should be, duplicate rows, and dates written in different formats.
    Tell me what happens in each case. Do not fix anything yet."

*Use for check 3, Ask for a plain-English explanation.*

!!! say "17. Walk me through it"
    "Explain in plain English what happens, step by step, from the moment
    [the input arrives] to the moment [the output appears]. Say where
    data is read, changed, left out or deleted. Use no code in the
    explanation."

*Use for check 4, in a new session that has not seen the earlier one.*

!!! say "18. Second review"
    "You are reviewing work written by someone else. Read brief.md, then
    every file. List anything that breaks a rule in the brief, anything
    that could give a wrong result without an error, and anything
    unsafe. Do not fix anything. Put the most serious first, and tell me
    how I could confirm each one myself."

*Use for check 5, at the end of every build step.*

!!! say "19. Summary of what changed"
    "Summarise what you changed in this step: each file, what changed and
    why, in plain English. Then list separately anything you added that
    I did not ask for, anything you installed, and anything you are not
    sure about."

## Fixing

*Use when you see an error message.*

!!! say "20. Here is the error"
    "I ran [what you ran] and expected [what you expected]. I got this
    instead, pasted in full: [the whole message]. Explain what it means
    in plain English before you change anything. Then propose the
    smallest fix and wait."

*Use when there is no error but the answer is wrong.*

!!! say "21. Wrong result, no error"
    "The result is wrong and there is no error. I expected [expected] and
    got [actual]. Do not change anything yet. Follow one input through
    the program step by step and tell me where what happens differs
    from what the brief says should happen."

*Use when two fixes for the same problem have failed.*

!!! say "22. Stop and think again"
    "We have tried to fix this twice and it still fails. Stop.
    List what we tried and why each attempt failed. What are we assuming
    that might be false? Suggest a different approach or a smaller step,
    and do not write code until I choose."

*Use when going back to the last save is quicker than repairing.*

!!! say "23. Back to the last save"
    "I want to return to the last commit and discard everything since.
    First show me exactly what would be lost. Then tell me the git
    commands you would use and wait for my yes before running them."

*Use after any fix, before you save.*

!!! say "24. Check the fix did no damage"
    "Run every test and every known-answer case again, not only the one
    that failed. Show me the results. Tell me what else the fix touched
    and whether anything that used to work now behaves differently."

## Explaining

*Use when the assistant uses a word you do not know.*

!!! say "25. Explain the word"
    "You used the term [term]. Explain it in two sentences with an
    everyday comparison, and tell me whether I need to do anything
    about it."

*Use before running or approving a command you do not recognise.*

!!! say "26. Explain the command"
    "Before I run this, explain it piece by piece: [paste the command].
    What does it change, can it be undone, and what is the worst that
    could happen if something is wrong?"

*Use when an answer sounds confident and you cannot tell if it is right.*

!!! say "27. How sure are you"
    "How confident are you in that answer? Which parts did you check by
    running something or reading the files, and which parts are you
    assuming? Tell me how I can verify the parts you are assuming."

## Finishing

*Use when the tool works and you want to be able to run it in six months.*

!!! say "28. Write the README"
    "Write a README for someone who has never seen this project: what it
    does, what must be installed, how to run it, what the inputs must
    look like, and what to do when it fails. I will follow it word for
    word in a new terminal window, so leave nothing out."

*Use before sharing, pushing to a remote copy or publishing. The assistant reads the files to do this, so cancel and replace any secret it finds.*

!!! say "29. Sweep for secrets"
    "Search the whole project, including the git history, for passwords,
    API keys and personal data. Give me the file and line for
    each one without printing the secret itself. Tell me which files
    git should ignore, and what to do about anything already committed."

*Use as the last step, and again before anything goes online.*

!!! say "30. Are we done"
    "Go through the Done when part of brief.md line by line. For each
    line, say whether it is met and what shows that: a test, a run, or
    something I must check myself. Count nothing you have not verified.
    If this will be public, also list what a stranger could do with it
    that I would not want."

## When a prompt does not work

A prompt is a starting point. If the answer misses, the usual causes are that the assistant lacks something you know, or that the request was really two requests. Add the missing fact, or split the request and send the first half. If the session has become long and confused, start a fresh one with prompt 4. Chapter 8, When it goes wrong, covers what to do when a problem will not shift.
