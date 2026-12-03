---
label: Episode 9
---

# Episode 9

**FCG009 - FCPX Workgroup Workflow  (feat. John Davidson)**

Compound Clips as Sequences and Shared Storage in a workgroup environment, that’s what John Davidson from Magic Feather Inc. has been preaching since April of 2013. John’s company has chosen to put their oars into the Final Cut Pro X waters. We also get into Smart Collections and how to wire Macs with 10 Gigabit Ether net

---

## Download

- [MP3](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3)

---

## Featuring

- [Chris Fenwick](http://chrisfenwick.com)
- John Davidson - @MagicFeatherInc

---

## Transcription

This transcript was generated from the episode audio. Select a timestamp to listen from that point.

**[`00:00.000`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=0.00)** Well, if you've been listening to the show since the beginning, you'll realize I've been on a little bit of a hiatus for the last few days. Actually, I think it's been more than a week. Anyway, my name is Chris Fenwick, and you're listening to Final Cut 10 Grill, FCPX, Grill, the Grill, whatever you want to call it, I don't care.

**[`00:16.500`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=16.50)** Just listen. At any rate, let me explain why the pause between episode 7 and now episode eight. So the way this works in the podcast during world is you get this account, and the account has a finite amount of space per month, and imagine like, you know, the the bon, you know, Lucy, Lucille Ball's bonbons running off the end of the conveyor belt.

**[`00:41.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=41.16)** Once one show rolls off the 30 day conveyor belt, you can put on a new show. Well, I was so excited when we started the show, I started just bumping out shows like every couple days and one day I even mistakenly put up two.

**[`00:52.260`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=52.26)** And so at any rate, my account basically, it works fine if I'm going to do one show a week, but it does not work well if I want to do 2 shows a week or 2 a day. So, I say all of this by way of the fact that, you know what?

**[`01:06.240`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=66.24)** I would love to do more shows. And I do think that at some point we're going to seek out some sponsorship, a little money to help pay for all this, and then I can maybe up the account and, you know, do a better job.

**[`01:17.340`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=77.34)** So at any rate, that's a little backstory about what's been going on for the last week and a half or so. Today, we have a great guest. I was so excited to find John Davidson. John owns a company called, or I don't know if he owns it, but certainly he's a principal, I think he's the boss, whatever.

**[`01:33.540`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=93.54)** A company called Magic Feather, Inc. and they're in Valencia, California down in Southern California. And he does a lot of, I think what he called it was, it's been a while since I made the recording. They call it like alternative marketing. At any rate, they have an full final cut 10 shop.

**[`01:51.120`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=111.12)** He's not a fan of the avid, avid backward spells diva. He's not a fan of the avid. He chose not to go the premiere route. He, like all of the guests, is really digging Final Cut 10, and he chooses to use that as I do.

**[`02:07.260`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=127.26)** At any rate, the thing that's unique about John is that he's using it in a multi-user environment, which is one of the things that all the detractors say you can't do. Oh, you couldn't possibly use vinyl 10 across the network. Well, John's going to explain, like, like, literally, like, get your pad of paper out and you're going to want to take down some notes.

**[`02:24.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=144.48)** I'll try and put them in the show notes. I acknowledge I'm very bad at that. Which, by the way, we would love to have a volunteer to help do that. We, when I say we. At any rate, John is going to go literally like piece by piece of all the stuff, and he's also going to give some great recommendations of some consultants that he dealt with when he built his network that he has all of his edit sweets on.

**[`02:48.180`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=168.18)** At any rate, let's go to this interview. Hope you enjoy it.

**[`02:54.420`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=174.42)** This is John. Hey, John, it's Chris Fenwick. How are you? Chris, as I live and breathe. Good, how are you, man? So, John, thanks for doing this. Thanks for taking the time to do this. I really, really appreciate it. Yeah, yeah. fun.

**[`03:06.780`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=186.78)** So tell me a little bit about, um, 1st of all, uh, we're speaking now with John Davidson from Magic Feather, and uh, you guys are based in beautiful Valencia, is that correct? That is correct. I don't know how I remember that from reading through your website really quick.

**[`03:23.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=203.16)** I just, I don't know, the map and Valencia just seems like a punchline to a joke every once in a while. Tell me a little bit about magic feather. What do you guys do? We're basically an on air promotions department for any network that needs it?

**[`03:35.820`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=215.82)** Um, what that means is on-air promotions being promos, movie, like trailers, um, movie tie-ins with networks like, uh, for example, we just did one for the Hobbit and Discovery Channel. tied in with their show, Go Gold Rush. We just did some stuff for Mob City, for tea, and tea, and then we did a Thor spot for Discovery.

**[`03:59.100`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=239.10)** We just did, we tie in a lot of different products in this sort of co-branded entertainment world, which is where an advertiser blends their brand with a networks brand in a kind of unique and creative way, and it's sort of enhanced advertising, where the viewer perhaps won't change the channel or skip 30 seconds ahead.

**[`04:21.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=261.48)** Right, right. Actually, you know, now that you mention this, it seems to me I've seen a few. I remember watching something recently and I want to say it was like in the middle of like a cop show or something and coming out of the previous commercial.

**[`04:40.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=280.44)** Like the 1st 2 shots. I felt like I was watching the episode. Right. But in fact, all of a sudden it cuts to the close-up. It's like, you're not the CSI chick. And it was like, you know, boy, I'm really hungry. We should go to McDonald's or something.

**[`04:57.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=297.48)** I mean, I don't know what it was, but it seemed like it seemed like there was a very subtle tie in, very clever in today's day and age where people grab their TiVo remote and go, and start whipping through a C spot, you know?

**[`05:11.100`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=311.10)** Yeah, I feel like this is going to be the future of advertising for television networks because as everything moves closer and closer to just being a full online experience and not so much cable and broadcasting. Yeah. People are going to get really spoiled by Netflix. And to compete with that, networks are going to have to provide something that enhances the experience as opposed to just now take a 4 minute bathroom break.

**[`05:37.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=337.62)** Exactly. Yeah. And the number of commercials in a in a commercial break these days, it's getting it's just getting ridiculous. It, it, yeah, it's so, so this is kind of a pioneer area within both promotions and advertising and a lot of different networks are creating their own advertising agencies to deal with it.

**[`05:57.600`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=357.60)** And so we kind of are a vendor that handles a lot of that. But we also do regular on-air promotions as well. Great. Well, let's talk about the hardware you're using. So that's kind of what we're here for on Final Cut Grill.

**[`06:10.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=370.62)** So what is your experience? When did you 1st start playing with Final Cut 10? The day it came out? Before it came out, I was very excited about it. I was like, this is gonna be awesome. The whole concept of magnetism intrigued me and mostly I was just glad that we had an Apple app that was representing their pro apps versus Final Cut 7 and its previous iterations, which really, they were kind of like that satellite set of programs from Apple that really didn't feel like Apple.

**[`06:47.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=407.16)** didn't they didn't look like Apple. You know, I mean, you use use iPhoto in 2000, uh, 10 and it was vastly different than Final Cut 7. Yeah, I mean, clearly Final Cut was based on 90s code. Right. And so so it was nice to just see something fresh and new because I get bored looking at the same flat gray background with tiny text and it just, it was old.

**[`07:14.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=434.16)** So it was great for me to see that. But then, you know, and I'm everyone went through it. It's not, you can't do OMF exports? Dear Jesus, what happened? How did this miss the boat? We really, you know, this we needed this.

**[`07:27.840`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=447.84)** And so the 1st day, it did pay for itself. We did a little joke video for one of our clients at 20th century Fox. And so that I went online. I was like, okay, I did pay for it today, so there's that.

**[`07:42.240`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=462.24)** And then we pretty much let it just sit there for the next year. Okay. And then, uh... At that time, were you cutting in Final Cut or Avid? Final cut. We don't do happen. Right. No. We have a name for Abbott. Shitty Clicks.

**[`08:01.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=481.44)** You might want to edit that out, but you just click, click, click, click, can keep clicking until the spots made. Um, but, uh, yeah, so, so we, we were final cut 7 and uh, we work also with After Effects heavily and and creative suite.

**[`08:17.040`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=497.04)** Right. But for editing, Final Cut all the way. I mean, that was, I had used, I'd worked with avid, um, before, uh, up until the foundation, founding of my company, and then I realized like, whoa, I can get an $80,000 avid symphony, standard definition, uh, on a system that maybe you shouldn't connect to the internet with, or I can get a brand new Mac with a raid and all this cool stuff for 10 grand.

**[`08:44.700`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=524.70)** So that's, that's kind of, that made the decision for us. Kind of an easy decision at that point. pretty much. So I'm glad we went with it. So a year after Final Cut 10 comes out. What was the thing that made you, now, had you been looking at it for that year and watching the slow incremental upgrades?

**[`09:05.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=545.16)** Yeah, and what I would do was I would put, um, you know, assistant PAs, things like that on on tasks with Final Cut 10 that were what I considered personal projects like, um, I really love the idea of, uh, of uh, HD podcasts that are just images and scenes that run for about 30 minutes, like a beach scene and things like that.

**[`09:28.080`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=568.08)** So I had, um, I had one of our PAs like just, just cut together scenes and just learn how to work with one long stretch of uh, video of the beach that I took in, uh, um, somewhere on the beach in California, sunsets and uh, scenes like uh, the Golden Gate Bridge, uh, and uh, just, just random cool scenes.

**[`09:48.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=588.48)** I loved the idea of not really editing it and just having it. Nothing really ever came of that. But things were the kind of projects that we would work with it on just so that we weren't completely flatfooted if a big change came, like what came with, I think, 10.03, which is when we started getting broadcast output from Thunderbolt.

**[`10:10.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=610.44)** Right. And then 04 came, and after 04, um, 1004, uh, final cuts, 104, one of our clients had a big meeting in LA about, and I can't, obviously, disclose which one because they're not, they're not ready to go public with it. Um, but they had a thing and they were going to do a shootout between Premier Avid and Final Cut 10 because they wanted to stay um, forward focused and and looking 5 years down the road.

**[`10:40.500`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=640.50)** Obviously, Spinal Cut 7 wasn't going to continue to be. Yeah, that was sinking ship, definitely. Right. So a lot of people are still paddling around in it.

**[`10:52.560`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=652.56)** Now when I open it up, it's just like the saddest thing ever. We only use it to black tapes.

**[`11:00.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=660.36)** And that's it. That is it. So, uh, so anyway, they had a shootout between, they were going to schedule a summer task between teams of avid people, Final Cut 7 people, and, uh, I'm sorry, avid people, premiere people, and Final Cut 10 people.

**[`11:16.260`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=676.26)** And so they did the shootout and they tested it and they made mockup spots using all 3 systems and they actually said at the end in August, they announced, we really like Final Cut 10. Now, I, and then as I said, once, you know, we get a couple of things worked out, we're going to switch.

**[`11:33.240`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=693.24)** And so then I sat here and back then I think there were just 3 of us. It was this summer 12 or summer 13. Summer 12. Okay. So, so really, it was April when they announced it, uh, 2012. So a year and a half ago.

**[`11:48.300`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=708.30)** Right. And as soon as we heard the mockup, they even hinted that they kind of liked Final Cut 10 more. And we were in this room with all these avid guy vendors that, you know, they were just like, oh, oh, just visibly reacting negatively.

**[`12:06.060`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=726.06)** And that kind of reaction, yeah. That made me want to be on Final Cut 10 that it would upset those guys. Well, because I'm kind of an asshole. So I said, let's do this. Uh, and so... It's go time. Yeah. Me and my editor came back and we were just like, that's it.

**[`12:25.380`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=745.38)** We're gonna we're gonna do this. So we started from that point on. So Magic Feather was chosen to be the representative of the Final Cut 10 users, correct? Oh, no. In this in this shootout? No, in the shootout, they had teams from their own staff.

**[`12:42.180`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=762.18)** They created 3 different teams internally. And we were just hearing about it. To do a shootout like this, some people would say, well, it doesn't matter what the tool is. It's the power of the storytelling. And yes, of course, it is all of that.

**[`12:56.580`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=776.58)** But the fact of the matter is, if you have to work in a big environment and a big work group and you have to have, you know, functionality and interoperability. Well, yes, actually the tool does matter. But to stage a shootout is difficult because the shootout is only tells you.

**[`13:15.780`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=795.78)** It doesn't tell you how powerful the tool is. Tells you how powerful the dude is. Right. I mean, that was that was a pretty pretty ballsy move by the network. Um, and but, you know, and at the time, like, I was, especially when we got broadcast playback at NAB 2012, NAB, whatever.

**[`13:33.840`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=813.84)** That was when I was like, okay, well, you know, we just need someone to take a lead here. And it was this client. And so when they, and we've always said, wherever this client goes, that's where we go, um, because they're big and they have a lot of editors and a lot of vendors and, uh, So my mind is racing, reading through your resume here, I would wish you could tell me, but I understand you can't keep going.

**[`13:57.000`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=837.00)** So then, well, they wouldn't be my client afterwards. Understood. I totally understand that. And yeah, no, I get it. So, um, so anyway, they they came out at the end of the shootout and said that they're probably going to go to the switch to this, they hope to get a couple of things fixed, which I think probably by fix, what they mean is what's about to come out.

**[`14:18.120`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=858.12)** You know, the, I don't know if it's Final Cut FCPX next is what I'm thinking it's called. No, I think we're calling it 10 point. It'll be 10.one. So it's going to, so I think this is going to have some significant updates, especially in terms of working with shared storage.

**[`14:35.640`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=875.64)** Um, probably like my feelings about, uh, you know, um, using compound clips versus projects. Yeah, I want to get... I want to talk about that for a second. Don't go too far down that path, but keep going on this idea. So anyway, as soon as that client said that, we were, um, one of the 1st networks we were working with when we met, we made the decision to switch was A&amp;E, and their branded entertainment division.

**[`15:04.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=904.62)** Um, and so we started working on storage wars and uh, shipping wars and uh, all these shows. All the wars. Right, you know, because if there's a reality show, it's about war. So, and so, so we were doing a lot of that stuff.

**[`15:18.960`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=918.96)** Like Kardashians. It's a whole different one. Exactly. A war on taste. But then, um, I think they're probably... War on America. Right. It is. It's horrible. It's, you know what? When I go, I'm from South Georgia when I go home on a tangent.

**[`15:35.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=935.16)** Every girl comes up to me and she's like, do you know Kim Kardashian? You ever work on the Kardashians? like, no, get me out of here. Oh, so sorry. It's terrible. It's the worst thing ever. So anyway, so back to the working on A&amp;E stuff.

**[`15:56.760`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=956.76)** That was that was the 1st big network that we worked with using Final Cut 10, and back then, if you recall, we didn't have any ability to export AAFs. So we were working with just exporting roles. as individual audio tracks. And, you know, a lot of people are like, oh my god, that's so terrible.

**[`16:17.760`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=977.76)** Well, not really. I mean, it was exactly the same as how we used to work with Digibeta. you know, before, you know, I remember I'd take a tape in, and they would digitize it, and then they would do, you know, strip silence.

**[`16:31.740`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=991.74)** Right, right, right. If I may, I want to ask about the compound clip workflow. Okay. I have been crediting Ron Dawson with turning me on to that. And he says, oh, no, no, no, you got to talk to John Davidson, and that's part of the reason why I sought you out.

**[`16:49.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1009.44)** Are you patient 0 here? Are you the 1st guy to come up with this theory? Okay, I'm not going to take credit for it. The theory came from the head of production at the network that was testing it. Ah. Now, his... the as of yet unnamed network.

**[`17:09.060`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1029.06)** Right, Mr. X. Mr. X. And I had been kind of going back and forth because I was, while I wasn't working with them directly, they kept in contact with me because we were that vendor that switched. Like, we were that crazy, like, I call it the, where the canary of the mine, um, because we, we didn't just, we didn't just test, test it.

**[`17:31.860`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1051.86)** We just said, screw it. We jumped all the way in. In terms of using compound clips? In terms of using Final Cut. And so so working with this guy, he, um, I want to say that it was before 1006 came out that he suggested it.

**[`17:51.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1071.48)** Or maybe he was, maybe it was right when it 1st came out. Because, you know, before compound clips were just kind of groups. Right. Um, and that was it. And they didn't really, there was a fundamental difference in how compound clips worked before from 5 to seven.

**[`18:07.080`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1087.08)** There was a big there was a big change. John, just for people who aren't aware of this workflow theory, why don't you explain it? Um, instead of using, and this, this was what we, the client suggested we, um, try compound clips as versions.

**[`18:24.180`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1104.18)** And so what that means is instead of using a project to edit your, uh, your, your cut or whatever you're editing in, you just hit option G in the event and you create a compound clip, which normally would be used to hold multiple clips and groups and things like that in an old project style edit. In the new format, the way we were using it, the compound clips are essentially a new sequence.

**[`18:49.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1129.62)** From Old Final Cut 7. If you think about it like that, suddenly it's awesome. And you jump in. And a lot of people are negative about it. And they say, oh, there's a risk of corruption and whatnot. We have only had in the history of 18 months.

**[`19:05.100`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1145.10)** You know, we've probably cut a 1000 different. I mean, God, I can't even imagine how many compound clips we've created edits of. But it's only had one issue. And that was on a project that had about 10 layers of custom Final Cut Pro generators that we'd made in motion.

**[`19:23.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1163.28)** And they were doing so many things at once. It just blew its mind. Um, and I think that would have probably happened in a project, but actually the way I salvaged it was I would click on it and it would crash. And I would click and it would crash.

**[`19:34.920`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1174.92)** And so I would, I timed my click before the crash to copy and paste into a new project and that's how I got it out. I mean, at least it was, yeah, at least it was a database. versus a, you have to hit control or command S because every time I'd make the change, the change would stick.

**[`19:52.920`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1192.92)** And when it would reopen, I would make one more step towards the goal of putting a compound clip in a project and then breaking apart. You know, it's really interesting you mentioned, it really is a database. I'm wondering if somebody like, you know, Philip Hodges is going to come up with a, you know, database correction to it.

**[`20:10.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1210.44)** At some point, you should be able to open up the the event library and just look at it in a text editor. Well, there are a lot of people that work on these things like Andreas Keel has several products. You know, he has to create disk image, which is what we use to make our spars disk images.

**[`20:30.060`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1230.06)** I remember you showed that in the tutorial that you did. Yeah, so that's, he created that, and I think he's got, uh, some other new stuff now that actually does a little bit of what you're talking about. unless you search through the event and I think the metadata without having Final Cut open, but I could be wrong.

**[`20:46.320`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1246.32)** So at any rate, we're basically, and I've now adopted this. I got it from you through Ron Dawson. You know, we stopped using projects about, probably only about 8 or 9 months ago. And it has been awesome because the concept of duplicating a project means you have to duplicate the render files.

**[`21:07.500`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1267.50)** Right. And when you're not doing that, you save a lot of disk space. That makes versioning and you know, versioning up for another crack at something, go much faster, correct? Correct. And also one of the issues that you run into is when you have a lot of projects, even if you use folders, um, it gets super cluttered.

**[`21:28.860`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1288.86)** And your events and projects just get enormous because you're duplicating render files and all that crap. But when you do it within the event browser, you can create a preset that just shows comps. Or, like you say, like, maybe you just have a compound clip and then add a 2nd parameter as a rule for your, um, for your preset keyword.

**[`21:52.140`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1312.14)** What do you call it? Smart collections Yeah, so here's a here's a trick. I've been doing. This might be what you're talking about. So I make a smart collection that is designed to seek out all compound clips. Right. And so I name that, um, ZZ all, and I do ZZ, so it's at the bottom of the list.

**[`22:13.560`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1333.56)** Then I make another keyword collection called current. And I put both of these in a folder called sequences. And then what I'll do is I will, I take my current, you know, highest number compound clip and I keyword it current. And so when I click on the current keyword collection, I know that that's the most recent timeline.

**[`22:38.760`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1358.76)** I can go back into the ZZ all, and I can see all the previous iterations, but then when I when I want a version up, we call it. I duplicate the current one. I change the number. I wish it would just add a new number like After Effects does, but, you know, it has to do copy because it's the Apple way.

**[`22:55.860`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1375.86)** But I delete, you know, hit I hit the enter key and the backspace 6 times and change the number. And then I'll remove the keyword collection from the previous version and all of a sudden, boop, it disappears out of the current hole.

**[`23:09.420`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1389.42)** Yeah. I think the way we do it is we have a compound clip. We have the one rule is a clip is a compound, and then a 2nd rule within that smart preset, which is text has an asterisk in it. So all current ones, the compound clips has an asterisk in the name.

**[`23:27.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1407.36)** And it's a really easy, quick way to see what our current edits are. Yeah, you've done now, again, remind me where this multiple part tutorial about your workflow that I saw. Was that on FCP Co? That was on FCP Co, and it's on YouTube if you search for Magic Feather Ink, I think.

**[`23:46.800`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1426.80)** That was, you know, it's the same reason why you've created your podcast is why I made that. And that was... Just dispel a bunch of myths and rumors. To say that, dude, you guys can do all of this stuff that you do on avid or are trying to do on premiere.

**[`24:04.320`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1444.32)** You can also do it final cut in. And working with Shared. I got to say, you have not been in South Georgia very long because you throw the dudes out like a true Californian.

**[`24:14.640`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1454.64)** I got burned by Bill and Ted when I was in 6th grade and it never left. great. Yeah, no, I mean, I agree. And and I was very inspired by the system that you have. And if I can, I'd love to kind of break down some of that.

**[`24:29.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1469.28)** So 1st of all, John does this great walkthrough of how magic feather rooms are wired together and you really got to watch it because so many people that say, oh, you can't work in a multi-user environment and you can't do this and you can't share, and all of that is just wiped, you know, all it's just wiped away.

**[`24:52.920`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1492.92)** And you've done a really amazing job at kind of sort of, um, I'm going to say sort of crack, you know, peeling the onion back of the OS and the, um, uh, you know, the the networking capability. And clearly it works. It seems like it's working very well for you. Now, you're using a centralized server, correct?

**[`25:24.180`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1524.18)** And that's what your sand is attached to? Well, we don't have a sand. We work as a, we work with a NAS. Okay, so help me out here because I'm about, I'm just behind you in terms of this understanding. So, uh, breakdown difference between San and NAS.

**[`25:40.380`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1540.38)** San is a storage area network, I think. And it's, it requires special software to connect to it. And it also, like, I think XSAN wants fiber versus 10 gigabyte ethernet. Now, what we've and then an ass is just basically like a hard drive managed by a Mac on a server.

**[`25:58.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1558.62)** Okay. Or then that is the server. So Naz is network attached storage, correct? Correct. And, you know, sand people will tell me like, oh, my gosh, you got to get that. And then they pay all this money every month. Well, yeah, we're a really small business and I prefer options that I can control and create myself.

**[`26:19.080`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1579.08)** And, uh, so we've actually, I'll give you the scoop. We've changed our office since that video was made. We expanded about 3 months ago. And then we also, at the same time, relatively around the same time, we upgraded 10 gigabyte ethernet. Let me ask you that because it seems to me in that video you were mentioning giggy and now you're doing 10 gigabit.

**[`26:41.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1601.52)** So what kind of hardware are you using with the 10 gigabit ethernet? A neck gear, 10 gigabit switch. Bob Zellen is a guy on Creative Cow, and he's a networking guy, and he's, he, and I kind of got to be pals. Um, on Creative Cow over the over the years.

**[`26:58.920`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1618.92)** He, uh, he kind of, what's his name? Bob what? Bob Zellon, Z-E-L-I-N. He, uh, he's got a good reputation for just uh, skewering people on online because, you know, they'll come on there and like, hey, I want to be able to connect 10 computers and edit 4K Rock.

**[`27:16.560`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1636.56)** Using USB 2 and a chicken wire. Can I do it? My budget's $50. and then Bob will get on there and have a meltdown on them and it's and it's pretty hilarious. So anyway, he told me, before this, in the tutorial, I was using a small tree, what I call Peg 6, but it's really PEG 126, something, and I was using a small tree 6 port card, and that worked fine at the time for what we were using it for, but now we needed more connection to more sweets.

**[`27:49.560`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1669.56)** And so Bob was telling me that he's got this, he had gotten this amazing workflow with 10 gigabyte ethernet and Thunderlinks to Thunderbolt ports. So I said, hey, screw it, let's do it. So we upgraded our hard drives to a pro Avio 16 drive array and that's been really great.

**[`28:14.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1694.52)** That gives us about 60 terabytes. Okay. And then, um, and we, and with an ATTO, R 680, uh, we're getting about, um, 1900, read, write. Now, what's the auto device doing? Uh, the, the R680 is the card needed to manage the data in the raid created with uh, the proAvio hard drive array.

**[`28:42.540`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1722.54)** Okay, so hold on. I'm gonna slow you down here. So it seems to me, I saw you guys using IMAX in your video. And so you're taking Thunderbolt off the back of the iMac through a thing called a Thunderlink, okay? That's an ado Thunderlink, and that's about a $1000, and you plug Thunderbolt from your iMac into the Thunderlink, and then the Thunderlink connects using Cat 6 cable on a 150 foot run to the server room.

**[`29:14.100`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1754.10)** And then that goes into the uh, 10 gigabit ethernet switch by neck gear, which then, uh, connects to the addo card, which is mounted in a 2008 Mac Pro. Okay And that gives us on iMac. And your proavio is attached to the Mac Pro.

**[`29:36.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1776.48)** Yes, and the pro avio is connected through the R 680. And then the neck year is going into another 10 gigabit like hard from, I think, Ado as well, that, uh, that connects to, It's weird. Like, think of the server as a Mac Pro, and then you have the ado card going to the raid.

**[`29:57.780`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1797.78)** And now, if you were just editing off of that Mac Pro, you'd have 60 gigs just to edit off the Mac Pro and it would be crazy fast. Right. The networking card then connects as well to the net gear, which then sends out 10 different 10 gigabyte ethernet wires to all the different suites.

**[`30:14.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1814.28)** Gotcha. And that's what we're using to do. It's complicated. Nope, I got it. I got it now. Yeah. No, it's whenever you're uh, whenever you're describing a thing like this, you know, you always have to kind of do it step by step.

**[`30:28.320`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1828.32)** So we go from the iMac to the Thunderlink, 10, that converts it down to 10 gigabit, that goes cat 6 up to 150 foot run into the, let me think. I think it can even go 600 feet with cat 6, actually. Well, we'll do 150 in this discussion.

**[`30:45.300`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1845.30)** Then we go into the net gear switch and the net gear switch plugs into the addo R 680, which is... Well, no, the neck the neck ear switch plugs into a card inside the Mac Pro. A separate card runs the hard drives.

**[`31:02.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1862.52)** Okay. So, and that's the R 680 runs the hard drives. Yes. And then the uh, the 10 gigabit card. You tell I'm making a shopping list here, John? Yeah, well, you know what? All you gotta do is call Bob Zellen. He will walk you through exactly what you need to buy.

**[`31:17.640`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1877.64)** like you did with me. He'll team viewer into your Mac and set it up for you. It's great. It's a great solution. And perfect for small businesses like ours. That's awesome. Yeah. I really do think that our business is probably, you know, 6 months to a year away from this type of a solution.

**[`31:35.340`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1895.34)** So then, yeah. And so then I'm sorry, I'm sorry, go ahead. when you the Thunderlinks will get about 400 megabyte read, right? But if you have a Mac Pro with a PCI card, that's getting up to 650 megabyte reads, which is insanely fast for network storage.

**[`31:56.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1916.28)** Uh, and that, that's, um, That's something that's going to be interesting to see how that competes when the new Mac Pros come out. With Thunder Thunderbolt too. But that speech comes from Mavericks. It wasn't that fast until Mavericks came out. So something happened in the way Mavericks connects to network shares that sped things up.

**[`32:15.420`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1935.42)** Okay, I'm going to ask you a trivia or I'm going to ask you to divine some future here. Where do you think Apple is going with the OS names? The next one is gonna be Fresno.

**[`32:33.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1953.48)** No, I don't I don't know. I had this discussion with a few people off the air and some people think it's going to be extreme sports references. I think it's going to be amazing worldwide surf spots. Um, someone, but somebody else said, you know, locations in California because Apple always says, you know, designed by Apple in California.

**[`32:55.080`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1975.08)** And Fresno's in California, so maybe you're right. Right? No. I hope not. That's gonna, that's gonna be, there'll be some bad business insider articles about Apple if they do that. Yeah. I got the new Bakersfield OS. Right. Steve Jobs would have never allowed that I'm going to a surf spot to myself, but that's off.

**[`33:16.140`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=1996.14)** Yeah. That's off. My guess is they might go wine country next. On something? I think we're going to see like Rincon and the pipeline and, you know, stuff like that. Yeah, I've, it's, who knows? I mean, they did cats for over a decade.

**[`33:33.840`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2013.84)** So surf spots seems pretty logical compared to that. Right. So that's your hardware. And then so the the Mac Pro that has the the big raid attached to it, you're not actually working on that. It's just acting as a server. No, that sits in a server room and that its only job is to disseminate video to the all the different suites.

**[`33:58.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2038.62)** Okay. And then you're using the connect to sand command in to get at this data? No. We don't do that. In fact, we never use that. So you just reach across the network and open up now or using sparse disks for the jobs or no?

**[`34:15.780`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2055.78)** Sparse disks. You cannot mount a location on a NAS. You can only mount a location on a sand. But if you use sparse disks, it's a trick that makes the Mac think that it's a mounted hard drive. We do that. We do that over gigabit in the office.

**[`34:32.880`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2072.88)** We find that it's not quite as robust as a local drive, and I'm not so certain it is, so let me tell you my story. So we've been doing the sparse disc for about a year, something like that. And we recently upgraded all the rooms to have Pegasus R 6s on Thundertube.

**[`34:52.920`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2092.92)** And we have found that when we open the sparse disks across the network, they are not stable. And I don't know if that's the Thunderbolts problem or the OS. So you're you're mounting just through Finder? Yep. Okay, that's your problem. Okay, so how else can you do it?

**[`35:14.820`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2114.82)** That's why we have a central room that's a server. What this neck gear guy does. is it's evenly distributing video to all the different rooms. If you don't do that, I think you're connecting with SMB or something like that. When you just do it through Finder.

**[`35:29.940`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2129.94)** Finder doesn't have flow control and things like that. That has to be done, uh, through a mounted network. So, so, you know, when we want to, when we boot up all our Macs, we hit go, connect to server, and then we punch in AFP, colon, backslash, backslash, and then whatever IP address, 19216, whatever, uh, we've set up, and the server Mac is doing a lot more than just hosting the drive. It's actually, um, you're enabling jumbo frames.

**[`36:02.040`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2162.04)** You are, you're increasing the amount of flow that it's going to go through because what's happening is when you mount over Finder just from one room to the next, you're not really getting, Bob Zellen would be better to explain this than me.

**[`36:15.540`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2175.54)** Um, because I hire him to do this for me, so I don't have to think about it, but, uh, you know, this is this is the kind of reason why you want a NAS server versus connecting. Because we used to do what you did too.

**[`36:27.120`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2187.12)** And again, we found that we were getting laggy video playback. It wasn't working right, and this was the final cut 7 that we were doing it. So the solution that we use now, we don't really hit those limitations, like I said, we're hitting 650 megabyte per second.

**[`36:43.080`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2203.08)** If you're doing this with gig E, you're not going to get faster than probably 110 megasecond on a good day downhill with a winning back. So that's that's why you, I mean, you could even get a Mac mini. Yeah. And plug, and since you're running Thunderbolt in the Mac mini from your Pegasus 6, you're going to get a consistent 110 gig 110 megabytes per second.

**[`37:05.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2225.52)** Um, it's it's definitely something as you expand you want to look into because, uh, shared storage is awesome. And I love that we can have 60 terabytes that we can all access instantly. We switch, uh, we, we mount sparse disk images so much.

**[`37:22.320`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2242.32)** We're switching between projects so often that we had to install intercoms so I could pop and say, hey, Mark, drop drop Walmart. We're working on that and then Mark unmounts it, and then we mount it on. And on my system, and then, I mean, we bounce around so much that it's, it's pretty wild.

**[`37:38.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2258.52)** And that plays into why I kind of avoid 3rd party plug-ins. Right. Um, you know, if we want to use this as a transition to why we don't use a lot of, uh, you know, fun glows and stuff like that is because I want to be able to, if I need to move this footage over to a new Mac or just something just so we can open it. Because sometimes we... So this is a very, this is a common problem.

**[`38:02.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2282.28)** And frankly, for much of my career, I have avoided plug, the plug-in world, because when you move a job or a project between machines, if you don't have, I mean, there's nothing worse than having, you know, a motion graphics guy. So, oh, yeah, I'll send you my file, and then you go to open it, you realize you need $2,500 worth of plug-ins just to make an AE project open.

**[`38:25.260`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2305.26)** Oh, Sapphire. Damn you. Trap code. Exactly. Okay, trap code you should get. That's the best one, in my opinion. their stuff is amazing. So at any rate, yeah, no, that was another thing that you mentioned in your studio walkthrough that you guys create a lot of your own plug-ins.

**[`38:45.720`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2325.72)** Right. But in, but to be honest, there is so many, there are so many very affordable, very friendly and quite a few free plug-ins available in the Final Cut 10 world, that that's, that's a whole show in and of itself. If you if you were working by yourself.

**[`39:04.860`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2344.86)** If you kind of have like, let's say you're a wedding shooter editor. Yep, that's perfect for you. If you're in Nebraska and you are the local guy that makes commercials for your town, you are set. You buy every plug-in, you can get their 50 bucks.

**[`39:21.900`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2361.90)** It's stupid cheap. Um, I mean, it's, you know, core slice X is an awesome, awesome, uh, plug-in, and it gives you the animat capabilities that that is pretty much the only thing I missed from Avid. And what's I don't know this one.

**[`39:39.480`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2379.48)** What is animat? Animat was basically a quick way to make a dirty animated mask, frame by frame, and avid. And, uh, you know, we used to, I can't believe how much, how much, how many graphics we used to work on in avid back in the day, and we would use this in symphony to, to just, you know, finesse a mask or things like that.

**[`40:00.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2400.36)** Now, granted, everything else about the avid system sucked for me. I can't even imagine the world of having to step into a graphic. I mean, when you think about it, like, did you ever work with Avid? I owned an avid had it for 3 months, sold it at an enormous financial loss and moved from there to a Media 100, used that for a couple of years before I got onto Final Cut at about version two.

**[`40:26.820`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2426.82)** Yeah. Okay, so I guess these things didn't happen, but back when you were familiar with having, but... Well, no, I mean, I wasn't I wasn't pleased with Avid at all. It just at the time, and you know what? I've had the avid people approach me multiple times in the last year.

**[`40:42.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2442.36)** to try and say, hey, you know, Chris, we could give you a test license. you know, blah, blah, blah. Uh, but, um, you know, I found back then it was just a click monster, like anything you wanted to do took about, you know, 5 times as many clicks as it did on the Media 100.

**[`40:58.800`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2458.80)** One of the guys that did the shootout for Mr. X. Mr. X at Network X testing Final Cut X. Right. They said that they had had carpal tunnel back when they worked with Avid, before they'd switched to Final Cut, 6 or 7 years ago.

**[`41:17.640`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2477.64)** Interesting. And going back to Abbott. He said, I started getting my carpal tunnel back. Yeah, that doesn't surprise me in the slightest. And look, there are really great people that work at Avid. It's it's an it's still an excellent system. Most of my peers that I know still work with it.

**[`41:34.740`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2494.74)** Um, well, I would say it's split half Final Cut 7, half avid. And what the work that they do with it is excellent. It's, it's, you know, tools versus the idea. The other thing to keep in mind, and this is interesting because you're actually finishing your jobs in house, correct?

**[`41:53.100`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2513.10)** Correct. So when you're done with it, you're making either a file or laying it off to tape and it is a done deal. That is what is going to hit air. Yeah, right. I write the spots, we edit the spots, we do the graphics for them.

**[`42:06.840`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2526.84)** We record that. Yeah, so we recently had a guest on digital cinema cafe. Andrew Maggio. And he's a he cuts commercial spots all the time. But he doesn't finish him. He's just cutting the content. He's doing really rough keys, you know, he says, oh, they don't have to look good.

**[`42:26.700`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2546.70)** That's all going to get done by the compositors. And so he's just roughing stuff in, picking the frames, picking the takes, and then tag, I'm out. He moves on to the next city while somebody else comes in and does all the finish work.

**[`42:40.680`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2560.68)** And that, frankly, that kind of like blew my mind. It's like, wow, I would love to. love to have that. the opportunity to be able to concentrate like that. We're a very small house, probably a fraction of what you were doing. And when it leaves, you know, we were talking briefly about picture lock. And I told him, I said, picture lock.

**[`43:01.500`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2581.50)** picture lock. You know when I get picture locked? I get picture locks when they hit play in a ballroom or in an auditorium filled with people. Right. You know, and it's not until then. And I've literally done multiple re-edits. The morning of an event, sent it via, you know, the interweb.

**[`43:20.160`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2600.16)** Yeah. off to, you know, some server backstage and they go, yep, we got the new version. We're gonna roll it right now. It's like, okay, is the audience in the room? Yep, we'll call that picture locked now. Well, you know, it's weird.

**[`43:33.000`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2613.00)** Every client has different needs, you know, for ABC. They did all the off, or they did all the onlineing, finishing and graphics and mixing. We would just basically crank out creative cuts, send them our project and final cut and an OMF. And we're done.

**[`43:52.260`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2632.26)** And that was amazing because you could just focus on the creative. And as long as you made sure it was exactly 30 seconds or however long it needed to be. That was that was your focus. And then they had an incredibly well-built and well-oiled machine to finish these out because they do dozens and dozens of spots a day.

**[`44:11.700`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2651.70)** It's a broadcast network. Now when we work with Discovery, we do all the finishing. We get their graphics packages and we build that and we customize it as we need to to satisfy the advertiser and the network. Um, and that's and that's great.

**[`44:27.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2667.36)** We enjoy that with TNT, they do their own graphics. They have amazing art directors and the head of art is one of my favorite creatives ever. And so they do their, their, their graphics in house, and then we implement them as needed through our spots, but we still do the finishing and the mixing.

**[`44:48.000`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2688.00)** So it really is every network has its own, uh, you know, odd little rules. And some want you to upload, some want you to deliver to tape. And so we keep an HD cam deck around just for one network. Can I ask who that network is?

**[`45:05.820`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2705.82)** Uh, you can. Would you answer if I asked? No, I wouldn't want to out there as being a little bit behind the times. That's funny. Yeah, that's great. Would you answer? No, I would not. You can ask, but yeah, so I mean, it's it's, uh, you know, every, I, as soon as that network, I think they're going to switch to uploads at some point as well.

**[`45:28.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2728.44)** And then, and then we're, we're fully digital. I wanted... I wanted to say that if there's something to really think about the people that are bigger naysayers about Final Cut 10, um, this is a component of, you know, the song Video Kill the Radio Star?

**[`45:47.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2747.52)** Yep, that was the 1st music video to play on MTV back in 1981. Internet video killed the TV network. Yeah, absolutely. And that's kind of, well, not necessarily a TV network, but the TV... Well, you know, I was just talking to a guy who was here at the office, one of our clients the other day, and he was saying that his 12 year old son, he says, he doesn't watch TV.

**[`46:11.220`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2771.22)** He watches YouTube. Right. You know, my boss, his, I don't know how old the oldest is, but, you know, his daughters, when they want to listen to music, they don't go to iTunes, they go to YouTube. Huh, you know? And so it is a completely different world and it's, you know, like it or not, it's the world that we're living in.

**[`46:33.180`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2793.18)** Yeah. So we're entering this phase where the traditional workflow. You know, the guys that consistently say, oh, I need to send OMFs. It's a workflow they developed 12 years ago and they haven't really evolved from that. 12 years ago. I was doing. OMF's a lot longer than that.

**[`46:52.320`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2812.32)** Yeah. Well, the world only started to exist when I started working... Well there you go. That's a good outlook. So, you know, this world that was created, it's changed. Everything is changing so dramatically. I remember when HDV 1st came out. Everybody crapped on it.

**[`47:11.400`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2831.40)** Oh, it's log GOP or whatever it is, and it's never going to be good. You can't do any grating on it. And then every reality show started getting shot with it. Yeah. This only, uh, I think Z one. That's what it was.

**[`47:24.300`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2844.30)** Um, every, every, I mean, we would, even 5 years ago, we were still getting footage shot, HDV for a reality network. And then you'd have people come up and say, oh, well, this network won't let you do anything less than DVC ProHD.

**[`47:37.560`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2857.56)** And it's got to be this. Meanwhile, that exact same network that people were saying this stuff about on all the forums was sending me HDV footage. So, I mean, it's very much, you know, as things get better and more advanced. People are gonna either get with the times and catch up or they're just gonna get retired.

**[`47:59.760`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2879.76)** And I think. Yeah, I mean, well, here's a great example. When I was at, uh, I used to work at a specific network. I don't, it's probably not a good note, a good thing to say, so about them, so I won't advertise who it was.

**[`48:12.180`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2892.18)** But, um, I worked at a place and, uh, they had. I won't say anything. It was somewhere somewhere between Africa and Hawaii. That's as far as we'll go. Identifying it. But anyway, they had a lot of they had a lot of in-house editors that were tape-based, CMX-based.

**[`48:33.240`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2913.24)** And as the transition to avid occurred around 2000. Some were able to make the transition and some were not. And so there was a big layoff. And unfortunately, a lot of these guys that didn't think that there was going to be a need to learn avid were laid off.

**[`48:52.200`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2932.20)** So that was kind of part of what I was trying to show people was that this is the future, whether you like it or not. This is how you can do what you need to do to stay relevant in the world. And so, um, you know, if Final Cut becomes, you know, the next the next big thing, great.

**[`49:09.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2949.36)** If it's premiere, great. If it's avid, great. I don't care. As long as people learn something and stick to it and stay with it. That's the most important thing. You don't want to get stuck in old workflows that will make you lose clients later because you didn't keep developing.

**[`49:26.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2966.28)** It's a constant, never-ending workflow development process. Absolutely. It is. And, and, you know, we, we hear this a lot. And it's a, it's a phrase that I've heard many times talking with people in the last month while doing interviews for this show.

**[`49:41.640`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2981.64)** You know, there are people who say, well, you know, we looked at Final Cut 10, but it didn't work into our workflow. It's like, hmm. Really? So you, so essentially that stance says, it doesn't do, it doesn't work my way. So it's out.

**[`49:59.040`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=2999.04)** I mean, I can understand why they feel that way. And for a larger network of, say, a 100 sweets, it can, it's going to be more complicated to implement something like Final Cut 10. It's really in its current iteration. A ski boat can turn a lot faster than a than a tanker.

**[`50:18.780`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3018.78)** Right. So, I mean, you, you know, you've got, um, people on MacBook Pro, retinas, uh, you've got IMAX, you've got these smaller, like, I think our solution is about as big as you can get with Final Cut 10 and and hope to even keep it working correctly.

**[`50:36.900`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3036.90)** What the next phase for Final Cut is going to bring, I believe, is that missing networking link. I feel pretty confident that my sparse disk, well, not mine, but the sparse disk image solution is going to not be needed. I think you're right. I think a lot of a lot of the complaints that people had are going to be eliminated in this one.

**[`51:01.680`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3061.68)** Is 110 or is 10.one point 0 going to be perfect? No, I think maybe probably 10.one. is going to be where a couple of little bugs get worked out. Um, but that's always the case with, with really any, any software, you know, the .0 release is always a little, uh, good luck with that.

**[`51:24.060`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3084.06)** Clearly, we are living in exciting times. I'm looking forward to this release. And I wanted to ask you, you know, I, this is not official. I haven't don't have this really worked out, but how would you like to join me and I know there's a few other guests that have been on the show that might join us to do a Google hangout when 101 comes out and do, you know, share back and forth.

**[`51:49.500`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3109.50)** Hey, look what I just found. How does this work? What have they done here? I think it would be a fun thing. You know, well, we can have a few key people, you know, have screen sharing capabilities and other people can view in and watch us live as we sort of crack it open and figure it out.

**[`52:05.100`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3125.10)** Would you be into that? Sure. I have not done a Google Hangout. So that would be kind of fun. Oh, it's kind of cool, actually. When you start, when you start a Google hangout, you can, you know, it starts with your with your eyesight camera, but you can also choose to choose one of your screens or even one of your windows to be the camera feed, if you will.

**[`52:28.680`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3148.68)** Okay. And so you can switch, and it's pretty easy to switch between your screen and your camera. Okay, that'll be fun. Now let's do it. Cool. All right. I should let you go. This has gone a little too long, but I look forward to talking to you more, and thanks again. I appreciate it.

**[`52:45.540`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3165.54)** Sure. And you know what? If you want to do a post launch chat, I would be down with that. Because a lot of the, you know, what we talk about, I feel like we're talking about it in really almost, even though it's still relevant, it's past tense.

**[`53:00.000`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3180.00)** That's why I haven't done any new updates is because with it's so close. I've actually... Yeah, I've actually held off on doing certain tutorials that I want to do because I think, yeah, I think that's going to die. I don't need to do that anymore.

**[`53:13.500`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3193.50)** I mean, there's, you know, I think probably a lot of the keyword tagging and metadata is going to stick. Oh, absolutely. But I think a lot of other stuff is going to change. And plus, there's so much we didn't even talk about.

**[`53:23.520`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3203.52)** Yeah, I would love to I would love to talk some more very exhilarating. Uh, John, how do people find out more about you and, uh, uh, sorry, Magic Feather, if they're in. Uh, Magic, Magic Feather, Inc.com, or uh, Magic Feather.tv points to it as well.

**[`53:39.360`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3219.36)** Very cool. All right. Well, thanks for sharing, and by the way, just so you know, you've been grilled.

**[`53:47.400`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3227.40)** Thanks a lot, Chris. Thanks, John.

**[`53:50.700`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3230.70)** Okay, that was John Davidson. I hope you enjoyed that. I did. John is a great guy. I'm looking forward to meeting him someday, you know, do a little face to face. Speaking of which, it is now going to be like, what, the 20th of December when you're listening to this, if you listen to it the 1st day, on the 25th of January.

**[`54:13.080`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3253.08)** Sam Mestman. Remember him? He was on like episode 2 or 3 or something like that. Well, Sam is involved in a group called FCP Works, and they're on the internet. You can look that up. I think it's fcpworks.com. It might be work.

**[`54:28.380`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3268.38)** I think it works. Check the show notes. I'll probably try and put it there. At any rate, they're doing this big event in LA. Um, and they're invite, you know, they have like AJA is going to be there. Apple, I think Apple is actually going to have an official presence at this.

**[`54:43.440`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3283.44)** And essentially what FCP works is, is it is a company designed to answer all your questions to do all the testing to forge out ahead and show you the best way to build, you know, your final cut editing facility. Final cut 10 editing facility.

**[`54:59.280`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3299.28)** So that's coming up on the 25th of January. I think they're going to do like a webcasty type thing also. But if you're in the area, I think it is a, I can't, wouldn't it be great if I had better details at any rate, I'm pretty sure it's a physical event.

**[`55:15.960`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3315.96)** It might be a web event. Go check out fcpxworks.com. I mentioned to Sam that I would mention that to all the good listeners. So thanks again. Also, I want to say, let me just click a couple things here. I want to say I'm overwhelmed.

**[`55:30.960`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3330.96)** I'm literally overwhelmed by the really great comments. I wish that I could email all the people that have, um, commented on the iTunes. Um, Cincy Fit Guy, uh, Klein BC, Scott from Jackson Spalding. I don't know what that means. Todd La Ford, um, And I just hate all these internet names.

**[`55:56.340`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3356.34)** Oh, David Dixon, I can renounce that one. Mo's. Apparently, Mo's used to have a Final F 10 podcast. And of course, you know, Ben's console, and there's always, there's always going to be a, uh, Mike, uh, Mike Carroll posting there. But anyway, I just want to thank all you people.

**[`56:13.020`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3373.02)** Um, the comments are really encouraging. And it helps it helps me, you know, get up the energy to do this every day or, you know, get up and do the interviews and whatnot. So thank you so much. If you want to go and give us stars.

**[`56:25.620`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3385.62)** I prefer the 5 star ratings. And or comment, I think it really helps put the show higher in the ranking. So more people hear about it. But of course, the easiest way for people to hear about it is just call your friends.

**[`56:39.540`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3399.54)** Tell them to download it. Tell them to listen to it. Um, and even I, I've even found, I had one comment with somebody, I think it was an email that I got, where a guy, I, I had been, uh, apologizing that the RSS feed thing wasn't working right, and he actually said, hey, your RSS debacle meant that I accidentally downloaded an FCPX grill from the digital cinema cafe feed.

**[`57:03.300`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3423.30)** And I gotta tell you, I'm really interested in taking another look at the software. So you can even tell people that think they don't they don't care about Funnel Catan, and they may, um, they may be pleasantly surprised. So that's why we do this.

**[`57:16.980`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3436.98)** That's why we get together and chat. And if you know anybody that I should be talking. to. By all means, send me a little Twitter message. Um, I might at Chris Fenwick. I think you should probably know that by now. And I appreciate all the listeners.

**[`57:30.240`](https://cdn.fcp.cafe/grill/FCG009-John-Davidson.mp3#t=3450.24)** So we'll be back in probably in a few days. I'm going to put up another episode. We'll talk to you later.
