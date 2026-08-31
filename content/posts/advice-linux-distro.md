+++
title = 'Advice choosing a Linux distro'
date = 2026-08-30
+++

This is a post written for the kind of person who watches programming influencers, or maybe for the kind of person who watches LTT. However, I'm comparing distros for general desktop use, not server nor gaming specific.

So what's the best distro? Fedora. Why?
- It's well configured by default, in large part because Fedora has close relations with many of the big Linux Desktop projects, like GNOME and systemd.
- Packages are mostly vanilla, which usually means they have fewer bugs.
- Even if it's not the most popular, it's popular enough, so you can find things like forum posts that solve your issues, or custom repos for proprietary software like [Sublime Text](https://www.sublimetext.com/docs/linux_repositories.html#dnf).

It's not without problems

- SELinux is an annoyance but easily sidestepped.
- There's not as many packages as other distros in the official repos.
- They shot themselves in the foot with codecs.

Go with either GNOME or KDE.[^1] Don't go with Silverblue/Kinoite, atomic variants are annoying when you need to work around their limitations.

There are of course other good options depending on purpose:

- Debian is nice if you won't use your computer more than once a week, because changes are infrequent.
- Arch is good if you're a teenager with lots of time in your hands,[^2]because it's a nice blank slate to _create_ your computing experience.

Both offer the option of choosing, again, either GNOME or KDE.

So there are various right answers, **but what about wrong ones?** Yes, there are those too:

- Distros that come with heavily customized GNOME, like Ubuntu, PopOS or arguably Mint. It's fairly common for these to have visual glitches, like white text on a white background. App developers then take the blame for things they [can't reallistically fix](https://stopthemingmy.app/).
- Distros that try to sell you on stuff. Ubuntu is the obvious example here with snap. Snaps are a _feature_ that makes your calculator [take 5 seconds to open](https://news.ycombinator.com/item?id=23773826). Although to be fair, my beloved Fedora is also guilty of trying to sell stuff, as I mentioned with SELinux.
- Distros that are derivatives of Arch, [especially Manjaro](https://manjarno.pages.dev/). Say, hypothetically, you needed a Windows computer, but instead of installing the normal one, you installed a pre-modded WINDOWS COOL JOHNNY EDITION because there's a fire effect when you click the start menu. If that thing was buggy as hell, would you be surprised? Yet many Linux users install cool johnny editions without a second thought.

The word "stable" has been intentionally omitted from this post, as it can be confusing on this topic.

[^1]: What are these and how do you choose? They're the way you use the computer. KDE is the customizable one, GNOME is designed to work one way only.

[^2]: Maybe it works too if you're going through a [midlife crisis](https://abyss.fish/your_dotfiles_are_not_a_distro).
