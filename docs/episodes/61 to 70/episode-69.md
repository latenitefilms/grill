---
label: Episode 69
---

# Episode 69

**FCG069 - So you wanna learn FCPX (feat. Chris Fenwick)**

I’m just getting started here! Yea, that’s Al Pachino from Scent of a Woman but today we are talking to the brand new FCPX user and I’m going to walk you thru the main stumbling blocks and pitfalls that trip up someone who is brand new to the app. There is a healthy dose of, “This is how I do it”, but I also try to explain the other ways of working in Final Cut Pro X.  If you are a more advanced user and find this to basic, maybe you’ll be able to share it with the new users you know and get them up and going a little faster. Interface tour Libraries, Browser, Viewer, Inspector, Effects Browser, Timeline, Timeline Inspector. Exporting logic - “Texas Master” verses, Send to YouTube etc.

---

## Download

- [MP3](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3)

---

## Featuring

- [Chris Fenwick](http://chrisfenwick.com)

---

## Sponsors

- PremiumBeat
- FxFactory

---

## Transcription

This transcript was generated from the episode audio. Select a timestamp to listen from that point.

**[`00:01.200`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1.20)** Good morning and welcome to another episode of Final Cut Grill. This is episode 69, and this is gonna be a special episode today. Um, I decided for multiple reasons, and you'll read through, you'll see through my scam here pretty quick. But I decided for multiple reasons that I really wanted to take the time and kind of do a special episode for somebody who's just getting started with the application.

**[`00:24.480`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=24.48)** Now, this is kind of spawned from a conversation that I had with somebody just the other day. One of my clients called me and he said, hey, one of my friends is trying, wants some advice, and, you know, we got to talking, and I realized that, you know, there's still a lot of kind of getting started issues with Final Cut 10.

**[`00:42.120`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=42.12)** And I thought it would be an interesting thing to kind of sort of do an experiment. And imagine I was sitting down with somebody who was brand new to the app and walk them through the handful of things that you kind of need to know when you're just starting to get over that and we've called it this many times on the show, the learning wall.

**[`01:00.600`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=60.60)** How do you get over the initial things that are difficult to learn in Final Cut 10? Now, the other reason why I'm doing this is I've had a busy personal week and a little bit of trouble finding a guest, and I didn't want to not have a show tomorrow, and I had reached out to a few people, and things didn't work quite as smooth as I was hoping they would.

**[`01:22.740`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=82.74)** So anyway, I don't have a guess. It's just me. If you're tired of listening to me, you may want to sign off now, but please, I think that this is going to be an interesting chat, monologue, if you will, about just some of the things that you need to sort of keep in mind when you're just cracking open this application for the 1st time.

**[`01:43.620`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=103.62)** And again, you know, if you're wildly, you know, advanced, um, maybe you don't need to listen to this and, um, and I don't want to waste your time, but it also might be something that you could refer somebody to who's just getting started.

**[`01:55.920`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=115.92)** And you know what? Maybe this would be a better video podcast, but today we're doing audio. So anyway, before we get started, I want to thank a couple of people. Number one, I want to thank the people at premium beat. They have been very generous to step forward and support this show and what we're doing.

**[`02:12.600`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=132.60)** And they have great music on their site. Uh, once again, it seems like I say this a couple times a week and I do, but, um, you know, once again, solved a solved a problem. Client came in, they had some musical ideas and they were like, uh, and I said, hey, have you tried premium beat?

**[`02:29.940`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=149.94)** And we logged on it within a couple of minutes? You know, we nailed it. So it's a great resource. We use premium beat all the time here at Slice, where I work, and they just, I can't thank them enough. And I also want to thank Nicholas Bond and all of the gang over at FX Factory.

**[`02:51.300`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=171.30)** They too have decided that they want to support the show and we're going to slip their comments in. Also, you know, so if you don't know, FXFactory, FXFactory.com is basically, what they have done is they've built a little ecosystem. And it is a great utility because when you when you get their app, when you download their app, it comes with a handful of plug-ins and you can try every plug-in that they sell with a fully functional version of the plug-in except for it is watermarked.

**[`03:25.140`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=205.14)** But it gives you the idea of what you can and can't do with something in it. I just think of so many times in the password, like, yeah, this is what I want. And you go, ah, I just spent all this money.

**[`03:34.500`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=214.50)** doesn't really do what I want. So anyway, FX factory lets you try every feature of the plug-in. And, you know, they have great stuff from a lot of people. As a matter of fact, they just announced, and I haven't downloaded this one and tried it yet.

**[`03:47.520`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=227.52)** I've been too busy, but there's a company called Hawaki Color, I believe, and I don't know who the developer is, but they just made a new match color plug-in. And I watched the tutorial, and it's fascinating. And anyway, it's worth looking at.

**[`04:04.560`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=244.56)** It's worth checking out, um, Hiwaki Color through FX Factory and, um, go support what Nicholas is doing and go support what Premium B is doing. Okay, so let's get started. If you were going to sit down with somebody who'd never used Final Cut or maybe you are that person, these are some of the things that you want to keep in mind as you're going.

**[`04:27.960`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=267.96)** So for starters, you have to decide and and you don't need to decide this right away, but it's something that you're going to deal with. Do you want to sort of abandon yourself to the library method, or are you going to use the, what I call the, well, what Apple calls the leave in place method?

**[`04:48.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=288.06)** Now, the library method. So let's talk about what a library is. Now, I'm going to assume you've used Pharmacet 7, and if you haven't, then fast forward a few minutes. But in the old final cut 7 days, we had a thing called a project file, and then we had a thing called a scratch disk.

**[`05:04.680`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=304.68)** Okay, so the scratch disk was where you captured all your media too, and where Final Cut rendered all of its render files too. And the render files were extensive. It'd be video renders and audio renders and timeline, you know, waveform renders and all that stuff gets put there.

**[`05:22.740`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=322.74)** So, that's the way Final Cut 7 works. Now, in Final Cut 10, in its current iteration, Final Cut, 10.1.2, the library method gives you the library has in it a database, which keeps track of everything that is in your browser. In other words, and I'll use browser just like I would have in Funk at 7, where all my files are stored and how they're organized.

**[`05:47.580`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=347.58)** And it also keeps track of all of your, um, timelines, what we would have called it, projects, what Final Cut 10 now calls it. And yes, we know these names are ridiculous and it's just what it is. You can't really change it.

**[`06:00.900`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=360.90)** But that is stored in the library. And in the library method, the library file, which is really what's called a, um, package contents, it's a, or a package, it also has all of your render files or what Final Cut 10.one.2 calls the cash.

**[`06:20.280`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=380.28)** So all of the render files for all of your projects are timelines are also stored in the library. Now, that may be the way you want to work, and certainly if you're just getting started, You might wanna try to work that way.

**[`06:33.720`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=393.72)** There are some advantages to it. And in a more simplified workflow where you don't have to integrate with a lot of people or other applications, surrendering yourself, so to speak, to the library method may very well be the best way to go.

**[`06:47.580`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=407.58)** What it's going to do is it's going to keep everything that you need for your project in that one library file. Now, of course, and this is a problem with any nonlinear editor or any editing package, I think that the developers of these applications think that we're just only ever going to use their application, and that's not really the case.

**[`07:07.320`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=427.32)** There's always going to be outside applications, you've probably heard me talk many times about how I always use Photoshop and after effects. I use them all the time. And my kind of general rule of thumb is, I mean, obviously I'm going to use Photoshop if I'm retouching images.

**[`07:23.040`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=443.04)** But if I'm making a static, um, text graphic, I will actually use Photoshop. If I'm making an animated text graphic, I'll use, of course, After Effects. Now, granted, there are ways that you can do many of those things right inside of Final cut.

**[`07:39.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=459.06)** And my reasoning has always been that I use the adobe apps instead of using the onboard character generators, and I've done this in all edit systems I've ever used. And the reason I use the adobe apps is that for tech stuff is that quite often the clientele that I'm dealing with, they are highly branded and highly stylized and highly aware of exactly how things are supposed to look.

**[`08:07.800`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=487.80)** And let's face it, virtually everything is designed in adobe apps. So if they're taking a piece of artwork that was, you know, a poster or a brochure or something and they want me to like animate that and make it, you know, come alive, if you will, they know what it's supposed to look like on that brochure.

**[`08:25.140`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=505.14)** And so if I try to quote unquote, recreate it, they're going to see like, oh, the curning is a little different or the letting, it's like, why bother? And quite frankly, a lot of times you can garner those assets from a client and say, can you give me that file?

**[`08:38.760`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=518.76)** Because I, I, I'll be able to take that apart and, you know, use bits of it. So that's why I use the adobe apps. But at any rate, back to the library. So the library method will keep all of your renders and all of your media inside that one library.

**[`08:56.040`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=536.04)** Now, why would you want to not use the library method if the library method is so convenient? Well, I'll tell you one really specific reason. I'm going to give you two. Um, I work in a work group environment. There's, you know, 4 or 5 systems around the office and we're, quite often, we're all working on separate things, but many times we are working on one project together or not everybody, but a couple of machines.

**[`09:19.740`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=559.74)** We will be working on one project together. And although, as of yet, we cannot put 2 cursors in the same timeline and say, I'm going to work the front half and you're going to work the back half. Quite often, what we'll have is we'll have one person creating assets and after effects and the other guy building out the final timeline.

**[`09:34.740`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=574.74)** And it's very handy when you have the ability to take media that's created or garnered on one machine, reach across the network and put it in a designated place. Now, in our office, we have a media folder that is outside of the library, and all of your media can live outside of the library.

**[`09:57.120`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=597.12)** Now, you could put the media outside the library and you could, you could then tell Final Cut or, uh, you know, allow Final Cut to import all that stuff into the library, which might make it easier to keep everything tidy. However, what you're going to do is you're going to double disk usage.

**[`10:13.920`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=613.92)** So you might have a 100 megabyte file outside the library. And if you allow Final Cut to import that into the library, now you're taking up 200 megabytes of space. So you might want to consider digging a little deeper in getting out of the library model and we're going to talk about that next.

**[`10:34.440`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=634.44)** So when, um, actually, we're going to talk about that a moment. Before we get into that because we have to get into the preference screen. I want to take you on a quick tour of the screen. And, you know, anybody can look at it, but I want to give you the terminology that we use in the show and actually what Apple uses.

**[`10:53.640`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=653.64)** So across the top of the screen, upper left-hand corner, you have your libraries, and you'll see the little, I call them the purple windows icons, and then you have your purple events. And, you know, I have yet to discover a reason why I would want to have multiple events inside a library.

**[`11:11.220`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=671.22)** One of these days, I'm going to find somebody who can really explain a good reason for that. But I will say that in our office, we start a library per job. We have one event in the library and that is for that job and then everything else is subdivided inside of there.

**[`11:25.860`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=685.86)** To the right of the library, sorter tool thing. You have your event browser, and you can see all of the different things that you're sorting through. And again, let's go back to like the Final Cut 7 versus Final Cut 10 world. In Final Cut 7, we would have the project file, which we would open up, and then we would see all of our bins, and our bins were kind of like folders, and inside those we would put things.

**[`11:51.300`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=711.30)** Well, in Final Cut, 10, inside the library, we can, basically, what you're doing is you're throwing everything into that library and then you're sorting it in various ways. And that's really the key difference between final cut 7 and final cut 10 or, frankly, final cut 10 and anything else.

**[`12:12.660`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=732.66)** And I like to think of it, I've used in the past, I think, maybe not on the air, but, you know, like the cargo pants analogy. You know, anybody who knows me and people make fun of me. I'm always wearing cargo pants, either, you know, 6 pocket cargo pants or shorts.

**[`12:26.700`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=746.70)** And I actually use those pockets. I carry stuff around in them all the time. But when I take a thing, like my cell phone, my cell phone is going to go in the lower left hand corner, uh, or lower, uh, what do you call it, the, the lower pocket on the left side, I always put my cell phone there, I always put my cash in my left pocket, I put my keys in my right pocket, my wallets in my right rear pocket, and I know where I store things because my pockets are kind of like bins.

**[`12:54.420`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=774.42)** But the problem is, or the advantage is, rather, of Final Cut 10 is I don't have to be so literal about this one thing is in this one bin. Because what I'm really doing is I'm putting everything into my library. And then I am using the power of Farokhatan to examine those things or sort those things, or sift through those things, or filter those things in different ways.

**[`13:21.780`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=801.78)** Okay. That's a mouthful. What do I mean by that? Okay. So imagine instead of being a guy with a bunch of shelves. And I take all of my stuff and I have to put it on the shelf and I have to remember, oh, this thing is on the shelf on the top shelf on the right side.

**[`13:40.560`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=820.56)** Instead of being the guy who has to put the stuff on the shelf, imagine you had a librarian. And I could say, here is my cell phone. Put it on a shelf. It's like, okay. So I've come to the library. There's like one of those little half-sized doors and I hand them my cell phone, I go put this away from me.

**[`13:59.220`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=839.22)** And then when I come back, all I got to do is ask for it. I need my cell phone. Okay? Well, here's your cell phone. And the librarian will come and give me my cell phone. So that would be like I was searching for the word cell phone.

**[`14:12.780`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=852.78)** Okay, search cell phone, boom, here's your cell phone. But I could make a keyword collection, and I could tell the librarian. I want you to remember everything that I ever give you that is a communication device. Okay. So that's like having a keyword.

**[`14:28.320`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=868.32)** And my keyword is communication device. So my cell phone will be keyword with the keyword communication device. My laptop would be keyworded with the keyword communication device. My office cell phone, my office desk phone would be keyworded with communication device. I might have a walkie-talkie that I use on the set.

**[`14:47.760`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=887.76)** Well, that's guess what? That's a communication device So now if I come to the library and I say, give me all my communication devices, I don't have to remember where they actually are. I only have to come to the doorway. And he's gonna bring me all of those things.

**[`15:00.480`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=900.48)** And so I don't have to remember where what pocket back to the cargo pants. I don't have to remember what pocket I put things in because I'm just going to make a request. Show me all my communication devices. Show me all my footage that was shot on day one.

**[`15:15.360`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=915.36)** Show me all of the JPEG images or the still images that I have to choose from. Show me all of the still images I have to choose from that I haven't used. So all of a sudden, I have a lot more power to look at my media because I am using the Final Cut libraries and events and the filters and the searching and all of the stuff.

**[`15:40.860`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=940.86)** Okay, so that's probably one of the key things that most people, you know, when they 1st start, when they get their head around, that metaphor, it's like, whoa, this is totally different than it was in the past. Um, another thing to keep in mind is that um, those, you can sort with, because you can put multiple keywords on things, I can quote unquote, store it in different ways.

**[`16:07.860`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=967.86)** And I've told this story in the past, but I'll do it briefly here of the job I did for BMW 2 years ago where they warned me at the beginning of the 2 week job. By the way, at the end of the 2 weeks, we're going to ask you to do a video about all of the pets that were on the road trip.

**[`16:24.660`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=984.66)** And so knowing that, every time I saw a picture of a pet, I keyworded it with, you know, pet or dog, I can't remember what I did. And, um, and then like about, you know, a day or 2 before the end of the trip, producer walked in, she goes, hey, let's do that pet video.

**[`16:40.380`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1000.38)** Now, because I had already been tagging these things with the keyword pet, it was a real simple matter to go to my keyword collection called pets. In other words, like going up to the half height door and asking the librarian, hey, for the last 2 weeks, I've been giving you stuff and some of the stuff I've been telling you is related to the pets.

**[`16:59.820`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1019.82)** You'd go, hold on, let me get you those 30 shots. So anyway, that is the way that the library and the browser work in your favor. Okay, we were talking about the user interface. To the right of that is the viewer. Basically, not a whole lot to say there.

**[`17:15.420`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1035.42)** To the right of there, if you open it is the inspector. Now, this is the thing that I've complained many times that in the Apple publicity on the website, there's only one photograph where you can actually see the inspector open and it's nowhere near the 1st page of the Final Cut 10 page, you know, you got to dig for it.

**[`17:33.300`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1053.30)** But there's a little um, a little button in the center bar. There's a high, there's a light gray bar, across the middle of the screen, and it's toward the far right side, and basically it looks like a couple little sliders. And you click on that thinking it opens up the inspector.

**[`17:47.640`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1067.64)** Now this is where you're going to, you know, do your color correction. It's where you do a lot of audio work. filters, transforming, distortion, cropping, all of that stuff, stabilization, rolling shutter, repair work, all that stuff is inside the inspector. And it's also where you can apply all of your audio filters and video filters as well.

**[`18:10.020`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1090.02)** Now, where do I get the video filters from? Directly below the inspector is the effects browser. Now, as a professional, or I, again, you know, I don't like delineating that, but, um, for people that are doing more advanced workflows where you might be sharing with other people.

**[`18:26.220`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1106.22)** You want to be really careful in the inspector because although there is a button that says, hey, I can browse on my iFoto images and bring them in, or, hey, I can browse on my iTunes music and bring that in, if you're going to be sharing this file with somebody else, and you're not using the, the full library method, you don't want to use your iFoto button or your iTunes button.

**[`18:51.600`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1131.60)** And the reason for that is if you put this job on another hard drive, on a hard drive and give it to another person. And you are not importing everything into your media, all of a sudden they're going to have missing media and that's not cool.

**[`19:03.000`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1143.00)** Okay, so that's the effects browser. And again, you have your effects, your iFoto iTunes, which I don't use, you have your transition, your text, your generators. Generators is a little weird, but actually come to think of it, it actually is exactly like it was in Final Cut.

**[`19:19.980`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1159.98)** Seven, there was that little button under the viewer. Um, and generators is where like, you know, you would get like a slub of black or a frame of white or, you know, quite frankly, there's tons of things in the generator browser now.

**[`19:34.860`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1174.86)** frankly, all kinds of crazy stuff. So to the left of the effects browser, again, we're doing a round trip around the user interface, of course, you have your timeline, and then in the far left, lower left-hand corner is a little tiny button, and when you open that guy, you get the what's called the timeline index.

**[`19:51.180`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1191.18)** And I've said this many times, but the timeline index, to me, I think is one of the more powerful things when you get down, especially toward the end of a job where you're trying to ascertain like how many music cuts or, you know, whatever is in a piece.

**[`20:03.600`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1203.60)** So it is a great way. It's basically a little database of everything that's in your timeline. And you can sort by the clips, you can sort by markers and tags, you can sort by rolls, and we're not going to get into that.

**[`20:15.420`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1215.42)** It's a little bit more advanced. So anyway, that is your basic user interface tour. Next I want to talk about is the preferences. Now, again, if you're just getting started, you're probably going to want to open up the Final Cut Poro preferences.

**[`20:27.720`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1227.72)** And there's a few things you're probably going to want to tink on, or think about, how you're going to use it. Now again, there is sort of the, um, I'm just getting started. I'm going to totally trust the library method. And then there's the more advanced.

**[`20:43.500`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1243.50)** I need to work with other people method. So we're going to call that the library method and the leave in place method. And actually, come to think of it, the guys at Ripple, they call it, they call it a managed library and unmanaged.

**[`20:57.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1257.06)** I can't remember what it's called. Anyway. So managed libraries, where is the library method, where you just trust Final Cut, put anything in the library you want. Okay, so when you open up the preferences, you have a grand total of only 5 little buttons, and some of them are kind of done.

**[`21:10.620`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1270.62)** There's basically nothing to do in general. I would leave that in the default settings. Um, The editing tab. What do I do here? Oh, okay. So at the bottom of the editing tab. I like to do 2 things. I set the duration for what I want, the default still image to come in for, okay?

**[`21:31.500`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1291.50)** And this is in seconds. It's not in seconds and frames, and that drives me crazy that you can't do this in in, you know, like one. 120, which would be 12nd and 20 frames. So please, Apple change that. It's ridiculous. It infuriates me.

**[`21:50.820`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1310.82)** At any rate, I set my still image to something that is relevant to what I'm working on. If you want a bunch of stills up for long period of time, set up for 10 seconds. But the other thing you could do is, you know, a lot of times, like, you know, 120 beats per 2nd is going to be about a 2nd long that you want your stills for.

**[`22:07.440`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1327.44)** Set your still image duration to 12nd and then import all your stills. You save a lot of time. This is also where you set the default duration. In the playback window, I will tell you that the one thing that I change all the time is the, I turn off the create optimized media for multicam clips, and that is a bit controversial, but I don't, I don't transcode media.

**[`22:34.560`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1354.56)** Most of what we deal with is like H264 footage, and if I don't have to, and with H264, I have found you don't have to. I don't create optimized media. So I turn that checkbox off. Likewise, in the import window and the 2nd thing they're transcoding, I turn off create optimized media.

**[`22:55.020`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1375.02)** Um, There are many people that say I'm crazy. Uh, Alex Lindsay from Pixel Core. He will tell you flat out, transcode everything. Decide your frame size, decide your frame rate, transcode everything, then import it. And he says, you know, you have less problems.

**[`23:11.460`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1391.46)** I will just say, I haven't had those kind of problems. But I certainly respect Alex. I just haven't had the same problems. This is also under the import checkbox. This is also where you would create proxy media, if you wanted to do that.

**[`23:26.820`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1406.82)** Now, most importantly here is at the top of the import window is the files section. And this is where you make the commitment. Am I going to embrace the managed library method by leaving it on copy to library storage location, or am I going to leave in place?

**[`23:48.660`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1428.66)** And I think that for somebody that needs to work with other people. So leaving place is going to do 2 things for you. One, it's going to allow people that are on other computers to reach in and touch, manipulate, modify or update files that you are using.

**[`24:04.080`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1444.08)** And two, it's going to save you disk space. Because copying stuff into the library means that you're going to double your disk space that you're using. There's other stuff here. I got to tell you, just leave all that stuff at default, I believe.

**[`24:18.120`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1458.12)** And then the destinations tab is where you would choose all of the different ways that you want to be able to export. We'll talk about that a little more in a bit. So that's the prefs walk through. Okay, one of the things that I want to recommend that people do when they're getting started with Final Cut, and again, and this, I've talked about this in many iterations, but it's always good to have a standardized way of working, and that means you want to build a template project or a template library with a template event with all of the folders and keyword collections that you tend to use on every job.

**[`24:55.980`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1495.98)** Give it some thought. Sit down and think about it for a while. And I think what you'll end up finding is that you can save yourself a lot of time by sort of standardizing some of this stuff. Now let me see if I can find, uh, I'm kind of surprised, my, uh...

**[`25:18.180`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1518.18)** Oh, I mean the wrong thing. Here we go. Close this. I want to, I want to show you or walk you, walk through some of the, um, the standard things that I do all the time.

**[`25:32.340`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1532.34)** Open library, temp library.

**[`25:36.240`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1536.24)** So, for example, in my temp library, I have an event called Starter Kit. I could call it anything, but in there I have 4 folders, and I have one folder called 00 sequences. So all of my sequences and ways of looking at sequences are in there. And it's a folder.

**[`25:51.720`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1551.72)** And although I can't put things in the folder. The only thing I can put in the folder is a keyword collection or a smart collection in there. I have one that I have a smart collection that finds all of my multicam clips.

**[`26:03.120`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1563.12)** I have a smart collection that finds all of my projects. If I have a smart collection that finds all of my compound clips. And I also have a keyword collection that's called current. And the reason I do that is, you know, many times you'll have many, many versions of a timeline. And instead of digging through the project's keyword collection, like, ah, or smart collection, where's the one, you know, what's the most current one?

**[`26:24.180`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1584.18)** I just drag it into there and I remove the keyword collection of current from older versions. So when I click on current, I can always find the most current timeline. I also have a folder called 01 media, and that's where I would put one keyword collection for every card.

**[`26:38.820`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1598.82)** And then I have a thing called 02 graphics and in there I have 2 things. I have a thing called Anim Renders. And if you've heard me talk before, that's where anything that I create like an after effects that's rendered and animated, I put in there.

**[`26:51.360`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1611.36)** So it's kind of a piece of media, but it's generated by me. And then I also in the graphics folder. I have a thing called PNG. So anything that's a still image, whether it be a PNGE or a JPEG or whatever, that would go in there.

**[`27:03.540`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1623.54)** And then I have a thing called a folder called 03 noise. And I have all my music, it's sound effects and VO in there. So anyway, that template event allows me to grab those 4 folders and drag them into any new event, regardless of what library it's in, and all of a sudden I have my standardized workflow, all good to go and ready.

**[`27:28.620`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1648.62)** So I'm making a thing. Now, let's talk about the timeline for a little bit. A lot has been talked about concerning the Final Cut 10 timeline. And the biggest thing that everybody talks about is, oh, I hate the magnetic timeline. Magnetic timeline is dumb.

**[`27:44.940`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1664.94)** And, you know, I'm going to say, I totally disagree. I love the magnetic timeline, and when you understand what it is going to do for you, and you embrace it, it really does save you a lot of time. Now, if you think about the way we used to move clips around in a Final Cut 7 era.

**[`28:07.020`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1687.02)** And if you, you know, if you were a power user, I'll say, you probably did things like this. Okay. So if I had 10 clips laid out, and I want to move, clip, I don't know, 2 to number nine, let's say. I could pick it up out of the timeline and drag it down my timeline, put it kind of above number nine, take clip number 10, drag it over, wiggle my new clip down in between the old 9 and 10, and then I would have to delete the space that I left where the clip number 2 was.

**[`28:46.020`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1726.02)** It's kind of cumbersome and it's very manual, okay? And interestingly enough, people are saying, oh, I want to work that way. It's like, really? Because, like, I've considered myself kind of a power user in Final Kit 7. So what I would do is instead of lifting that clip out of position number two, I would, um, and I can't remember the keyboard shortcut, because it's been a while.

**[`29:06.360`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1746.36)** But there was a keyboard shortcut for cut and ripple. So you're like, okay, and I think it was like, uh, I want to say like command shift C or command shift X. So it would cut, it would lift the clip out of the space between one and three.

**[`29:22.440`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1762.44)** And so one and 3 would collapse against each other. Oh, that's kind of like the magnetic timeline. Then I would take my timeline, my playhead down to the space between clip number 9 and clip number 10 or what was 9 and 10, and then I would do a ripple pace, which I believe was command shift V.

**[`29:38.760`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1778.76)** Okay. That's the way I used to work. But it took more keystrokes. Because to be able to, and I had to know that that was even a possibility. I think a lot of people don't know that you can ripple cut and ripple paste in Final Cut 7.

**[`29:56.640`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1796.64)** And that stuff that I did all the time. I did that all the time. And frankly, it was very powerful. You could even select like clips 2 through 7 or whatever and ripple cut those and then take those down to the end of town line, ripple paste, or, you know, one clip before the end of the timeline.

**[`30:12.660`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1812.66)** So ripple pace would actually take that last clip, which might be your final graphic and push it down to the end. That was kind of an advanced way of working. But the magnetic timeline actually works that way for me now. I don't have to think about it.

**[`30:25.800`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1825.80)** And if you want to cut a clip out of a place in the timeline and not have it ripple, maybe because you don't want to knock stuff out of sync with it that we're hitting music beats or something. Well, you could do that too.

**[`30:37.320`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1837.32)** So nowadays, when I want to move something, it just, it works for me. Now, if I want to cut something out of a timeline, or delete something out of the timeline and actually leave a space, I can still do that. I just have to hit shift delete and it'll leave a slug there.

**[`30:52.080`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1852.08)** And that way I won't knock stuff out of sync that's anywhere past that. Okay, let's go to my little notepad here. Flying through this stuff here. Oh, the other thing I want to mention about the timeline is that there are times where you don't want to deal with the ripple with the magnetic timeline.

**[`31:14.040`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1874.04)** And I'll tell you, the easiest way to deal with that is just go to your generators over in your effects browser or lay in a slug and just stretch it out the length of your piece. And if you want, you could put all your stuff above the slug, that's pictures, and all your stuff below the slug that's audio, and it's basically like working in Final Cut seven.

**[`31:36.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1896.06)** A lot of people don't think about that. And then the other thing to think about is if you, you know, I've had people complain that they just want to pick something up and put it at the tail end of the timeline. So that's pretty easy too.

**[`31:47.640`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1907.64)** All you have to do is go into what's called the position tool. Press the letter P in your in your uh on your keyboard. And now anything that you pick up and move will treat it just like it was in Final Cut 7.

**[`32:00.660`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1920.66)** Okay? So you can move it beyond the end of the timeline. And when I moved it out of the timeline, it left it automatically left a little slug there for you. So that's 2 ways of thinking of the timeline. I think when, again, when you start to understand how the magnetic timeline works for you, it's actually really, really powerful.

**[`32:20.940`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1940.94)** Um, but if you want to, if you don't want to surrender to it yet, then use the P key.

**[`32:27.900`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1947.90)** All right, um, next thing I want to talk about is um, is exporting. And exporting clips from your timeline. There's 2 major ways of thinking about it. Now, 1st of all, in Final Cut, you're not going to find an export file, you're going to find export XML, but that's not what I want to export.

**[`32:48.480`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1968.48)** I want to export the file. How do I do it? Well, much to my dismay. They used kind of what I would consider sort of a consumer word, but they call it the share menu, okay? And inside the share menu. One of the default settings is master file.

**[`33:02.040`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=1982.04)** And when you export a master file. You're going to do what Alex MacLean and I call the Texas Master. And the Texas Master is a full-sized, you know, full resolution, the codec of your timeline. Actually, I think it you can tell it what Kodak does to output.

**[`33:21.360`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2001.36)** But typically what we do in our office, we export our pro rose files from there. And we call it the Texas Master because it's the big foul. the big states. the really big one. And from that file, we generate anything we need to do.

**[`33:34.800`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2014.80)** Now I will say that a lot of people don't want to do that. And I understand why they don't want to do it. And there are some really attractive and, you know, tempting options inside a final cut. not the least of which is you can export directly to YouTube directly to Vimeo or even directly to Facebook.

**[`33:54.360`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2034.36)** And, um, that might be really attractive if you don't have enough hard drive space and you don't want to create that Texas master. I will say my workflow requires me to export that big file and then take that into a compression tool.

**[`34:08.640`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2048.64)** Now, I'm not a big fan of Apple Compressor. I use Adobe Media Encoder all the time. There are plenty of other media encoding applications. Um, one of the things that I learned from, um, John Davidson recently on the show that if you go to the App Store, the Apple App Store and you just search for uh, compression, let's try.

**[`34:32.160`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2072.16)** I'm gonna try that. Yeah, as to quote John, there's about a 100 options of things that you can use. And for example, I used one. I don't see it actually here, but it's called any video compressor, any HD? Any HD? I see, any, any video converter it's called.

**[`34:58.380`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2098.38)** So any video converter, no space between any and video. And you know, this is like a, I don't know, it's like a $5 app, $4 app, a $6 app, and basically from that one little tool you can export to anything. And the advantage of using my method where you make that Texas master is that quite often I have to deliver in multiple formats.

**[`35:20.700`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2120.70)** So once I have the base file output from that file, I disseminate all of the various compressions and sizes that I need to deliver. So that's why I do that. Whereas if you were doing, you know, the Apple prescribed method and say, I'm going to go, like, you know, file, share to YouTube, okay, that's good.

**[`35:42.480`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2142.48)** Now I need to make one for the iPad. So I'm going to have to do the same thing. File, share, devices, 720 P. You know, it's just, it ties up your app. What doesn't tie up your app? It bugs down your app.

**[`35:54.120`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2154.12)** So I'd rather just do all that stuff outboard. And that's my that's my view on, um, exporting, uh, that's my exporting logic. And again, I know a lot of people that very much swear by the send to YouTube thing. I get it, um, it just doesn't work for me, mainly because quite often, we have to go back and make additional and more copies of something.

**[`36:17.580`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2177.58)** Last thing I want to talk about is archiving. Now, archiving is something that's very near and dear to my heart because, as it turns out, quite often, a job is never really done. You just, you just run out of time and you stop working on it.

**[`36:33.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2193.06)** But what happens a lot in our business is that, you know, we make a deadline, we finish it, we get it out, the door, and then a week, a month, a year later. It's like, oh, hey, we want to revisit that project.

**[`36:49.080`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2209.08)** So everything that we do in our office is designed around being able to access something again and open something again. Now, one of the things that we do to make that easier is we always create what we call a job folder. And that job folder has literally everything in it that you need to open up that project and export that file.

**[`37:18.000`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2238.00)** It has all the media, it has all the renders, it has all of the, um, maybe after effects project files that were created to make, after effects, animations that happen to be in there. It has all of the sound effects, all of the, and, you know, it might sound counterintuitive.

**[`37:35.940`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2255.94)** Like let's say I do a bunch of, I don't know, civil war reenactment videos. Okay, fine. And maybe I have a lot of muzzle blast shots or something. Sound effects. Well, I would put a copy of each one of those sound effects into the noise folder or the audio folder in every job folder.

**[`37:57.600`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2277.60)** And it might seem like, well, Fenwick, that's kind of a waste of space. You're like tying up a bunch of hard drive space with, okay, let's talk about that. Hard drives are cheaper now. It's a sound file. It's not that big. I just put, I want to keep it all self-contained and in one spot because what happens quite often is we will hand that drive to another person, they'll open it up on another machine, and they need to make sure that all of the stuff is there.

**[`38:27.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2307.06)** Okay? And because of that, we need to have everything in that job folder. And when you open up our job folders, you'll see there's, uh, let me think, I don't, I think I may have trimmed it down by one folder. It is 13 folders.

**[`38:44.640`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2324.64)** Um, and there's tutorials on my website about it. And then at the top of it is the one library file. And that one library file is dated and it has the name and because it's dated and starts with a number, it always sits at the top of the folder.

**[`38:59.940`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2339.94)** And that is actually really handy. And, you know, there are many things that people do to organize their media and organize their folder. Some people number them so that they have a logical flow top to bottom. Um, if you keep them alphabetical, um, you'll, you know, you'll learn for stuff.

**[`39:19.020`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2359.02)** And I think the problem is, and I've said this many times, I'm not, and it's kind of embarrassing to admit it, I'm not a really strong reader. I heard so many times when I'm looking through a folder full of stuff and see, somebody will say, it's called blah, blah, blah, and I'll look up and down that folder multiple times and I miss it.

**[`39:38.700`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2378.70)** And it's kind of embarrassing. But what that has done for me is it's made me want to be very unified in the way I store things. I don't like reading for things. I like looking at the 4th folder now, and I know that's going to be, you know, the docs folder where all of the scripts and stuff are.

**[`39:57.300`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2397.30)** So anyway, that's the job folder strategy that I've practiced for, oh, good grief, since the mid 90s. When I 1st started using After Effects. You know, the origin of that is, you know, after effects and many other applications, by the way, are what I call referential apps.

**[`40:17.520`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2417.52)** So those are apps where when you open it, it is looking for media that is on your drive. Final Catan is a referential app. The files don't. Okay, let's change this, um, unless you're, unless you're using a managed library or the library method where you bring all of your media into the library, final Catan is a is a referential app.

**[`40:42.780`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2442.78)** And it is looking for media that is all over your hard drive. So as you start opening up the referential apps, if you have moved things on your hard drive or tried to clean things up, you know, the stuff will get lost.

**[`40:54.840`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2454.84)** You have a bunch of missing media. And that's why I came up with the method, you know, nearly 20 years ago, of creating a standardized way of working and I never even import anything into my app until I have put it in the place where it needs to be.

**[`41:10.320`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2470.32)** A lot of times people, you know, in a rush to get going. They'll be, oh, yeah, just throw this stuff in and start editing. And, you know, you're really better off, organizing your stuff ahead of time. And, you know, if you go back into the history of Apple and you listen to, you know, some of the old keynotes and stuff, like, for example, when Randy Ubilos created the 1st, um, I call it the black eye movie.

**[`41:34.380`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2494.38)** Um, you know, his argument was setting up a project was too difficult. That's what I believe he even said from the stage. He said, I got back from my family vacation and setting up a project was too difficult. It's like, okay, I hear you say that, Randy, but let me say that, you know, as an editor, that's what we do.

**[`41:56.580`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2516.58)** We have our folder structure, we put things where we want, we start importing things into our timeline, or into our edit system, and then we edit. And I realized maybe you don't do that every day, but we do. So I think one of the things that has really been the thorn in people's side when it comes to Final Catan is that Apple has tried to create an application for everybody.

**[`42:21.240`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2541.24)** And what that means is we had to satisfy that sort of Randy Abilos, it took me too long, too much time to set something up. And they're trying to make they are trying to make some of the things easier. But by shunning the entire app, just because there are things that are easier, for example, using the library method or the managed library and letting Final kind of deal with things for you.

**[`42:48.840`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2568.84)** It's not worth throwing the baby out with the bath water. Because what we also get is we get an extremely fast timeline that shuttles like crazy. We get an amazing organizational tool with the libraries and events and keyboard collections. People like Philip Hodges has been saying from the beginning.

**[`43:10.560`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2590.56)** It's metadata, man. It's all about the metadata, metadata, metadata. And I kind of admit that, you know, when I 1st started hearing Philip Hodges preach the metadata thing before I had decided, yes, I want to use Final F at 10. I would just roll my eyes.

**[`43:24.600`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2604.60)** You know, I was like, oh, come on, Philip, you know, how many times are you going to preach that sermon? But he was right. He was right all along. And it took me a while to get there. And if you haven't figured out by now after 69 of these one hour talks and interviews, I'm completely sold.

**[`43:44.940`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2624.94)** So that's my, this last 69 uh, episodes has been my personal testimonial about why I use Final Cut 10. Um, I would encourage you to um, look around and take a look at it. You also may want to take a look at some of the training materials.

**[`44:04.620`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2644.62)** Now, my personal favorite, and I will tell you, it is the only, um, training for Final Cut 10 that I've ever purchased is the stuff from ripple training. Mark Spencer and Steve Martin, not that one. These guys are gifted instructors. They have great content.

**[`44:26.040`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2666.04)** It's very reasonably priced. And if you haven't noticed, they do a lot of stuff for free on MacBook Weekly. And a lot of that stuff is available through fcp.co, the website. And so obviously they are committed to this. They, um, uh, you know, and and don't get me wrong.

**[`44:44.760`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2684.76)** I mean, I don't get a penny from these guys, but like I said, it's the only training I've ever paid for. So if you want to get well versed in some of the basics of Final Cut 10, I would highly recommend their training, I will also say that when Final Cut 10 point one came out, that they had, they were very generous and there was about 2 or 3 different episodes or chapters of their training that they normally charge for, that they gave away for free.

**[`45:17.100`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2717.10)** And they gave them away for free because back in the transition from 10.0 to 10. one. There was a little bit of cha-cha-cha you had to pay attention to. And they wanted to make sure that everybody, you know, made that transition. And now they even have additional stuff on 10.1.2.

**[`45:34.740`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2734.74)** And again, a lot of these things are free, but I highly recommend their training and even their plug-ins. And to kind of wrap things back up from the beginning, you know, ripple training, um, they sell their plug-ins through um, fxfactory.com. And uh, I will also say, I believe they have a whole new uh, they have a whole new, um, paid, um, uh, what do you call it, uh, lesson about audio sweetening, and I'm not seeing it, and I hope I'm not talking out of turn, but, you know, frankly, I've been talking for nearly an hour, and it'd be amazing if I didn't say anything wrong and all that time.

**[`46:17.220`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2777.22)** Anyway, great stuff from ripple training, and I personally, um, you know, like I said, it's only only training I've ever paid for. So that'd be a good place to get started. You can also find stuff on my website. My stuff is not so much, you know, hey, let's get started.

**[`46:33.300`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2793.30)** Step one, step two, step three. A lot of my training is designed for people that are already well versed in the basics and they're just trying to do some more advanced workflows. I would highly recommend if you like me and you love your after effects.

**[`46:47.160`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2807.16)** I have a tutorial on my website about using after effects and Final Cut 10 together. And I got to say, it's one of my favorite tricks that I use all day, every day. Um, so, uh, I really I want to recommend that.

**[`47:03.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2823.06)** Well, thanks for listening to this kind of off the beat, unusual episode of the show. If you've gotten this far, I feel like I should give you a prize because not many people want to sit around and listen to me talk for 50 minutes or an hour.

**[`47:20.220`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2840.22)** So, but thanks for listening. Feel free to share this with people that you know that are trying to get over that learning wall that we talk about all the time. Um, you know, without too many cuts and bruises and contusions on their forehead.

**[`47:34.140`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2854.14)** So thanks for listening. Thanks for supporting our sponsors, FX Factory, and Premium beat. They're great guys, and I'm very appreciative of the dedication that they have had to the grill here. And I ask that you, um, if you, you know what? I tell you what, even if you don't go spend money with them, go at least check out their stuff.

**[`47:57.060`](https://cdn.fcp.cafe/grill/FCG069-Getting-Started.mp3#t=2877.06)** But trust me, you're going to love what they have. Thanks for listening. This is episode 69. We're out. We'll be back Friday with another episode. Later, later.
