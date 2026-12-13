# Runtime verification: drive the real thing and watch

**You are here because** a claim can only be settled by using the running product, or the project's way of doing that needs upkeep.
**Bring back** what you did, what happened and under which conditions. Bring back a reusable routine only if one was needed.

For one simple check, just use the product. Build a routine only when it will be repeated. Page structure shows that something exists, not that people can see it. Your own walkthrough is not a user's experience.

## 1. Find the real way in

Read how the project is started and used: pages, commands, API, screens, accounts, sample data, existing test tools. Prefer stable handles, such as addresses, labels and commands, over screen coordinates or internal setters. Check whether copies share data or ports, and never drive a shared one from two places. If it will not start, find out why or say that it could not be checked.

## 2. The loop

Use the parts you need.

1. **Map.** For each feature: what people do, which code owns it, how to get there, what should happen and what else changes. Start with what matters most. One working route does not cover the others.
2. **Launch.** Use the real build and start command, with known data. An open port does not mean it is ready to use.
3. **Doctor.** A quick read-only check: is this the right copy, the right build, ready and logged in? Run it before the first drive and after anything strange. Restart a stuck copy instead of hoping.
4. **Drive.** Follow the public path with known inputs. Replace only outside services, and say that you did. Check that "test mode" really has no outside effects.
5. **Observe.** Record the action, the result on screen, errors, and what was saved or sent. Keep evidence outside the temporary folders.
6. **Clean up.** Stop only what you started, by its own identifier, and check that the evidence is still there. After "stop", do not even clean up.

Run the whole loop on one real feature, including a case that should fail, before relying on it. Fix it and run it again. One feature working does not prove the rest. If you tested a stand-in, say how it differs. Write down the exact commands that worked, what they need and what to do when they fail. Then go back and use it for the claim that brought you here.

## 3. Keeping a map current

For an ordinary change, drive only what the change could affect.

For a full audit that the user asked for, compare the map with the real features, drive every one, and mark what could not be reached and why. Reading the code does not count as driving it. Drive shared copies one at a time.

When the map and the product disagree, decide which is wrong:

- The description is old: correct it.
- The routine is broken: repair it and drive it again.
- The product is broken: report it. Fix it only if that was asked.

If only an audit was asked for, report all three and change nothing.

Report each feature as working, changed, or blocked with the reason.

## Open next if

- You are missing a way to control or see something: [capability](../shared/capability.md). Return with that one action, and do not start this over.
