# Browser acceptance (run in target project)
1. Serve gallery locally; open 390x844, 768x1024, 1440x900 and short landscape. Confirm no horizontal overflow, all sections and anchors accessible, no console errors.
2. Scroll story start/mid/end/reverse; sample --progress and capture screenshots. Resize mid-scene; verify no trapped scrolling.
3. Hover tilt center/edges, leave, touch emulate, toggle reduced motion; assert reset and no text/layout shift.
4. Disable JS and emulate reduced motion; verify content, navigation, static art. Mount/unmount controllers repeatedly; inspect listeners and animation resources.
5. Record profiler trace on representative low-end and mobile devices; compare static baseline and report G6. Review screenshots with independent G12 reviewer. These steps are instructions, not already executed tests.
