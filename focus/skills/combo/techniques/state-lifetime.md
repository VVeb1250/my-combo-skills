# State and lifetime

**You are here because** old data appears, two writers conflict, something leaks, or a cancelled action still has effects.
**Bring back** the rule that was broken, who broke it, and the smallest fix at that owner.

1. **Find the owner.** Who is allowed to write this state, who holds the resource, how long should it live, and who reads it?
2. **Follow its life:** created, used, released. Do this for success, error, cancel and restart. Look for two owners, copies kept in sync by side effects, a gap between checking and acting, and callbacks that outlive what they belong to.
3. **Write the rule as something visible.** "After logout, no request from the old account changes the screen."
4. **Build the nasty order.** The slow reply arrives last. The button is pressed twice. Cancel comes just after the resource is taken but before it is registered. Another writer gets in between. Force that order with a barrier or fixed schedule where you can, and check the state afterwards, not only the return value.
5. **Fix the broken rule, not the symptom.** Prefer one owner and the platform's own lifecycle or transactions. A lock around everything, or a longer delay, usually hides the order instead of fixing it.

For transactions, check the real isolation level, locks, retries and outside effects. Never blindly retry something that must happen only once. Check the API for the version that is installed. Keep the order and errors that existing callers rely on.
