# `/Verse.org/Concurrency`

- **Import**: `using { /Verse.org/Concurrency }`
- **Source digest**: `Verse.digest.verse` (`++Fortnite+Release-44.00-CL-61084164`)
- **Types defined**: 0

## Verse Digest Definition

```verse
# Module import path: /Verse.org/Concurrency
Concurrency<public> := module:
    using {/Verse.org/Native}
    # A parametric interface implemented by events with a `payload` that can be waited on. Matched with `signalable.`
    awaitable<public>(payload:type) := interface:
        (/Verse.org/Concurrency/awaitable:)Concurrency_awaitable_Variance<private>():tuple(payload) = external {}

        # Suspends the current task until resumed by a matching call to `signalable.Signal`. Returns the event `payload`.
        Await<public>()<suspends>:payload

    awaitable<public>() := awaitable(void)

    task<native><public>(t:type) := class<abstract><final>(awaitable(t)):
        @available {MinUploadedAtFNVersion := 4210}
        (/Verse.org/Concurrency/task:)Concurrency_task_Variance_Inherited<private>():tuple(t) = external {}

        (/Verse.org/Concurrency/task:)Concurrency_task_Variance<private>():tuple(t) = external {}

        Await<native><override>()<suspends>:t
```
