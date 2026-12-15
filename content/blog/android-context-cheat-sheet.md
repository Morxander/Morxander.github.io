---
title: "Android Context Cheat Sheet"
date: "2017-03-17T00:00:00+01:00"
slug: android-context-cheat-sheet
aliases:
  - /blog/android-context-cheat-sheet/index.html
---

![Android](/blog/assets/android.jpg)

I read an [article](https://possiblemobile.com/2013/06/context/) about [Android Context](https://developer.android.com/reference/android/content/Context.html) written by [Dave Smith](https://possiblemobile.com/author/daves/) and I found that this table (cheat sheet) is very useful, So I decided to copy it here to my blog to save it and make sure that I won’t lose it even if the original link expired.

*The common actions you can safely take with a given *Context* object depends on where it came from originally.  Below is a table of the common places an application will receive a *Context*, and in each case what it is useful for:&lt;/p&gt;*

|  | Application | Activity | Service | ContentProvider | BroadcastReceiver |
| --- | :---: | :---: | :---: | :---: | :---: |
| Show a Dialog | NO | YES | NO | NO | NO |
| Start an Activity | NO^1^ | YES | NO^1^ | NO^1^ | NO^1^ |
| Layout Inflation | NO^2^ | YES | NO^2^ | NO^2^ | NO^2^ |
| Start a Service | YES | YES | YES | YES | YES |
| Bind to a Service | YES | YES | YES | YES | NO |
| Send a Broadcast | YES | YES | YES | YES | YES |
| Register BroadcastReceiver | YES | YES | YES | YES | NO^3^ |
| Load Resource Values | YES | YES | YES | YES | YES |

1. An application CAN start an Activity from here, but it requires that a new task be created.  This may fit specific use cases, but can create non-standard back stack behaviors in your application and is generally not recommended or considered good practice.
2. This is legal, but inflation will be done with the default theme for the system on which you are running, not what’s defined in your application.
3. Allowed if the receiver is *null*, which is used for obtaining the current value of a sticky broadcast, on Android 4.2 and above.
