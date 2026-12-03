---
label: Episode 71
---

# Episode 71

**FCG071 - The King of Metadata (feat. Philip Hodgetts)**

A great log will make your edit smoother. The problem is, no one ever bothers logging footage in the field anymore. Philip Hodgetts has been on a quest for decades to create the perfect logging tool and he finally thinks he’s got it. On this episode we are going to dig deep into Lumberjack derived from data there google maps - computer generated transcript visually obvious but invisible to the computer - signs in the photo transform metadata - takes the source and transforms it into something else - LUTs

---

## Download

- [MP3](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3)

---

## Featuring

- [Chris Fenwick](http://chrisfenwick.com)
- Philip Hodgetts - @ PhilipHodgetts

---

## Sponsors

- PremiumBeat

---

## Transcription

This transcript was generated from the episode audio. Select a timestamp to listen from that point.

**[`00:00.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=0.00)** hit this little button for this little magnify button. Hey, good morning, welcome to another episode of Final Cut Grill. This is 071. Good grief. With Philip Hodgetts. So, um, uh, Philip Hodgetts runs a company called Intelligent Assistance, and they have several products that date back to Final Cut 7 era, and they also have a new product.

**[`00:23.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=23.64)** Well, it's not really new, but they have a thing called lumberjack. And we're going to talk a lot about lumberjack. And I got to say that, before you go, oh, yeah, lumberjack, I know all about that. I've seen people talk about Lumberjack.

**[`00:37.620`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=37.62)** I seen Philip himself live, demo, Lumberjack. And I think it, it, it, um, it suffers from being one of these things like you don't even know you need it yet, right? So it's like it, like I've said about Final 510, it solves problems you don't know you even have.

**[`00:54.540`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=54.54)** And I think that, um, I think that this episode really bears a good listen to because I actually get to the point in it where I'm much more interested in lumberjack than I was. I thought it was very clever before, but now I'm starting to see other ways that I can actually use it in some of the types of things that we do.

**[`01:16.680`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=76.68)** So I'm very interested in lumberjack. Let me just say that. Now, before we get going, I want to thank the people at Premium Beat for stepping up and choosing to sponsor this show, they've been very generous, and I'm very thankful that they believe in what we're doing to make this possible.

**[`01:35.280`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=95.28)** So if you have not checked out Premium Beat, please, I'm going to ask you, just go listen. Just go listen to some music and the reason I like Premium B is that the music is very easy to cut to. It doesn't dominate.

**[`01:50.220`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=110.22)** It sounds great. It's great music. And, you know, I've heard people say, well, you know, it's kind of repetitive. I was like, eh, you need to listen more subtly. And frankly, I don't want music to be a featured event. I want it.

**[`02:06.420`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=126.42)** it's my underscore So anyway, I dig premium beat. I use premium beat. I used it before they were sponsoring the show and I'm just thankful that they're supporting supporting what we're doing. So let's go to the interview now with Philip Hodgetts from Intelligent Assistance.

**[`02:26.940`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=146.94)** Hey, good morning, Philip. How you doing? I'm doing fine. Just be thankful it's not video chat.

**[`02:33.660`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=153.66)** Yeah, no kidding.

**[`02:37.200`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=157.20)** Well, that was good. That was the 1st goal of my interview. I got to tell you, I don't know why, but I'm actually nervous to talk to you. Why? I don't know. You know, I've been following you for so long. And I don't know.

**[`02:49.080`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=169.08)** I just, it's, it's kind of weird, but I, I, one of my goals was I wanted to get you to do one of your big Philip Hodgetts's laughs and I kind of got that already. So we're good, we're doing good. Everything's going good.

**[`02:57.600`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=177.60)** Okay, good. Go, one achieved.

**[`03:00.300`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=180.30)** So anyway, and it's still not even 10 in the morning. Yeah, there you go. I think one of the things that I've always appreciated about you and I've watched you now for a long time is you've always seen, you've always had the ability to like see through the fog of what is coming and kind of do that Gretzky thing where you get to where the puck is going to go.

**[`03:25.380`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=205.38)** And when you 1st started talking about Final Cut 10 and the whole metadated thing, I don't know, I know that you, you're the one person I know that has a shorter commute than me.

**[`03:37.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=217.02)** And I know that, and you know, we've talked before in the past and you said, oh, yeah, I don't really have time to listen to a lot of podcasts. So I know you don't hear this. I've mentioned you many times on this show.

**[`03:46.140`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=226.14)** And, um, in your uh, talking about, um, when you 1st started talking about AV Foundation. I was reading that, I was like, I don't get this. What's going on? And when you started talking about metadata. I was like, oh, good grief, can you give it a rest, but you were so right on.

**[`04:01.380`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=241.38)** You were so absolutely right on. And it, I don't know. I've always appreciated that about you. The funny thing about the metadata. side of things is that I don't really recall when I started talking about metadata as being important. I would imagine you could go back in your blog, but I know, but then he goes back before that, even, because that was why I put the blog together in the 1st place was because I wanted to share what I was thinking about metadata amongst a lot of other things.

**[`04:28.140`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=268.14)** But it just always seemed to me. I was always one of these people that logged meticulously right back from the 1st day I overshot anything. I don't know whether that's normal or not, but I had in my 1st edition of a sidecar file, was, in fact, a set of logs with a tape in a zip, a Ziploc bag, a very large Ziploc bag.

**[`04:48.540`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=288.54)** That was my 1st instance of a side car. Yeah, absolutely. I mean, I could, you know, that's that's best practices that I think that, you know, and this is actually just the trend in the in the business, when you, you know, to borrow the term and I hate it, but it does make sense. When you democratize the technology and you give it, you give everybody the access to it, the problem is, is everybody has the access to it.

**[`05:13.560`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=313.56)** That's true. I mean, this is up both the +and an negative thing. And I've been talking about this democratization, or more importantly, or to me, I think it's just simply a switch to where video production per se becomes another form of literacy.

**[`05:28.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=328.02)** And as with traditional reading, writing literacy, Most people read and write. Most people do not make their primary profession from their ability to read and write, but go back, you know, 150 years, and it was very possible for somebody to make a very good profession out of the fact that they could read and write.

**[`05:45.120`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=345.12)** Even slaves back in the Roman times were often the ones that could read and write because the slave owner was too busy. So I think that we are seeing a world where everybody produces video just to show their family, as part of a report, for all sorts of reasons.

**[`06:03.780`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=363.78)** So that's why we have, so many sales, along linear editing software, when the Department of Labor and Statistics says there's only 255000 professional film and TV editors in the country. So there's some distance between what's a professional film and TV editor and how do we sell a 1000000 seats of final cut pro 10.

**[`06:22.380`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=382.38)** Yeah, no, and I totally agree with what you're saying. As a matter of fact, I had a episode of a few months ago with a friend of mine who, unfortunately, has since passed away, but one of the things that he talked about, you know, he's an interest, he was a, Gordon Fleming, good friend.

**[`06:41.580`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=401.58)** Gordon had talked about how, you know, he was not an editor. He's a corporate, you know, uh, worldwide sales manager, vice president, whatever I can't remember his title was. But he was in sales. And he talked about exactly what you're saying, that the ability to push some files around and, you know, make a short sample of what he needs his staff to be able to do.

**[`07:08.100`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=428.10)** That was part of his literacy. Exactly. He was saying exactly what you're saying. And it is true that, you know, Apple has done that. You know, I, um, just Friday's episode was with a guy named Kat, uh, Chad Kukahiko, and he's, he's one of the guys that run, we make movies down there in, in LA.

**[`07:30.180`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=450.18)** And he said he goes, I'm a director. I'm not an editor, but he edits his own pieces because he says, I can't find an editor that I trust. And that can be a problem too. I mean, and people stay with software and workflows that, let us say, are not state of the art because they're proven and because it's the preferred workflow of somebody that they trust.

**[`07:50.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=470.64)** Yeah, exactly. Anyway, so you came from Australia. And I think like the early 2000, 2001, How did you get to the States? I bought a modem to join the medium 100 email list. Right. And I think that's where I think that's where you and I 1st crossed paths back in the media 100 days.

**[`08:10.440`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=490.44)** Very likely. And so, and there's a direct line between buying that mode and becoming part of that community, discovering that an early adopter who shares information they learnt last week, this week, is perceived as being somewhat smarter than the average. So I managed to manage to fool a lot of people that I knew what I was talking about because I listened to a lot of other people who collectively knew what we were talking about.

**[`08:32.520`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=512.52)** It's like a schoolteacher who reads tomorrow's lessons tonight and then teaches it in the morning. I have taught teachers teaching video production one week ahead of their class, yes. Wow. But that was that was high school, so that was probably not so serious.

**[`08:47.280`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=527.28)** But you were only a week ahead of them. Exactly. So, and when did you move to the States? Well, yeah, so it became that community. It started to, 1998 was the 1st year I came to NAB and discovered that surprisingly, people knew who I was, at least in that community. And we started producing training products for Final Cut Classic.

**[`09:07.560`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=547.56)** We were the 2nd product out behind DV Creators, and we got ahead a distributor and we decided that in 2001 that the distributor shipment wasn't really working out. They were really only interested in one of our products. So we came over for 4 weeks in February of 2001 and I got back to Australia, I think, sometime in 2003.

**[`09:30.180`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=570.18)** Oh, really? You can't, whoa, whoa, whoa. You came for 4 weeks and didn't leave for 2 years? Something like that, yes.

**[`09:39.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=579.00)** Turns out there's a funny phenomenon about Americans in general. And that is if you go out, step outside the country, you disappear into foreign and you kind of, and you kind of almost don't exist. Yeah, we call it dragons be there. Yeah.

**[`09:54.480`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=594.48)** something like that. So every time we were in the United States, things would move forward. And every time we were out of the United States, things would not move forward, even on things that were handled by phone and email, I found it a very interesting phenomena.

**[`10:05.880`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=605.88)** So because we were here, certain opportunities arose, to do the Boris Red, intelligent assistance, for example, existence, for example. Those sort of things arose because we're here. So we, you know, renewed a visa, business visa, renewed a business visa, and then decided to change it to a more permanent category.

**[`10:25.800`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=625.80)** Very cool. Yeah, no, I remember you from the media 100 days as well, because that's how I got to hear. And don't you think Final Cut Pro 10 reminds you of Media 100?

**[`10:37.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=637.86)** Ah, wow, that's an interesting question.

**[`10:42.480`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=642.48)** Oh, it doesn't, but why do youth say it does? The way that you can use Media 100 and it's big appeal was the simplicity of the approach, you know, almost anybody could grab Media 100 ingest material, put it out in a timeline, send it to After Effects, and then send it back out to a take.

**[`11:01.380`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=661.38)** Yeah, do you remember the Media 100 ads, fire your editor? Exactly. I did a comparison between a videography article that... See, that's all fading now. Somebody did. The founder. Yeah, the founder of John Molinari. Oh, Meet you 100. Oh, yeah. And then when and almost exactly the same speech when Steve Jobs introduced the iMac DV and iMovie and they were both talking about this democratization, having the editing tools on the desktop.

**[`11:31.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=691.26)** The unfortunate thing was that Media 100 is a hardware focus company or was in those days. And Apple is a software focus company largely. Yeah. Now, it's very true that that is what happened. Let's talk about, if you don't mind, I'd like to hear it straight from the horse's mouth, you know, the significance of the change from Quick Time to AV Foundation.

**[`11:58.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=718.86)** For most people, the transition is going to be fairly seamless because we're talking about things that largely are under the hood in the operating system. People do tend to think of quick time as that player, but the player was probably the least important part of quick time, and the player alone would, if you took the player and put it onto a system without quick time, then the player would do nothing because like Final Cut Pro Classic, it really is just built on these old quick time frameworks or application programming interfaces, people may have heard the term API.

**[`12:30.960`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=750.96)** It just, it's a, it's a great thing because it's, well, let's Apple do all the really hard work and the developer to sit on top of that and use the results very nicely. Now, the thing about quick time is that it's now a little over 20 years old, and you may have noticed a few changes in computers over that time, just a couple. I don't know.

**[`12:49.320`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=769.32)** I'm not really sure what you're talking about And so the, the, all-encompassing multimedia framework that was quick time and there was so much more to quick time than almost everybody ever, ever um, explored. I mean, you could do the whole empty set of transitions was built into quick time, or 133 of them.

**[`13:07.920`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=787.92)** There were filters. Wide Sprite, so what built our 1st intelligent assistance. When you have a 20, a 100 megabyte hard drive. You can't put 250 megabytes of quick time movies on there for a training product. Now, they were all done in Wide Sprite animation.

**[`13:22.380`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=802.38)** So they were incredibly small. We put 3.5 hours of training in something like 3.5 megabytes. Wow. Yeah, it's ridiculously small. But most of that is not being used anymore. I mean, the interactive components of QuickTime were never really used to their full extent.

**[`13:38.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=818.64)** I think largely because there was no business model for quick time within Apple. So time marches forward and we made an attempt to bring 32 bit quick time. Also, honestly, C API into the modern era a couple of years ago and started to do a 64 bit overlay called the QT kit. But QT kit was itself deprecated at the last WWDC, and deprecated means do not write new code against this framework because at some point it will go away.

**[`14:04.680`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=844.68)** Exactly. The MOV format is not going away. But a lot of the old codex that we use will lose access to those. AV Foundation, on the other hand, started on the phone. They show the QuickTime logo on the phone, but there's never been any media playback using QuickTime code on iOS.

**[`14:23.220`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=863.22)** And it seems that there was a point where QTKit was being developed, then there was a big hiatus and we saw the starting of playback of media on early versions of the iPhone and iOS. And that framework was called AV Foundation in the early versions, it was very, very sparse.

**[`14:42.420`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=882.42)** AV Foundation itself is built directly onto Core Media and Core Animation and Core Audio. So these are the low-level frameworks. And that's, truthfully, that's largely where Final Cut Pro 10 is written. AV Foundation is a higher level framework for developers to use, but if you want real serious control of your performance, you have to step down into the lower level and write more code yourself.

**[`15:06.180`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=906.18)** But now AV Foundation for Media Playback provides some very excellent tools for developers where we developed, Greg developed an app for our lumberjack system ecosystem called Backlogger, so that you can log existing footage. And it's a very simple app, because all, you know, for media playback, you simply call a, I think it's called AVKit, which provides you with a very simple configurable program, player that the programmer gets for like writing 3 lines of code.

**[`15:34.560`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=934.56)** Right. Um, I want to talk about your apps in a second, but so, so the primary thing that we're seeing as users is we're seeing this change, I, I, I've explained it to people, and probably wrong, that, you know, like, for example, QuickTime 7 is very much built on QuickTime, but QuickTime 10 is the beginning of sort of the AV Foundation cooks, correct?

**[`16:01.320`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=961.32)** Correct. Although it's had a kind of check in history. The 1st release of QuickTime Player 10 was still built on QuickTime, likely on TTKit, with a little direct call to the GPU for HT 64 encoded playback. So it was kind of a move towards the future, but wasn't, and it wasn't until Mavericks that the Quick Time Player 10 started to become a more fully featured player and built on AV Foundation.

**[`16:27.360`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=987.36)** Now, is this why we're starting to see more and more things not work in quick look in the in the OS? No, the quick look thing, like not showing quick look for AVIs, which it did in previous versions, is a deliberate decision on Apple's part to screw us over so that we will start to transfer everything into the new modern going forward formats because support for AVI playback in quick time will go away at some point in the future.

**[`16:53.700`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1013.70)** We don't know when, but at probably not the next OS release, but maybe the release after or the release after that. These things will stop, will go away. So the removing of those things from quick lock. It's purely to direct people and push people into that direction. Because Quick Look, the code was already working.

**[`17:11.760`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1031.76)** That's interesting. I was having a conversation with Kevin Monaghan from Adobe and I won't go too much into it because I'm sure I'm probably not supposed to talk about it, but whatever. And he was he was saying that it was, you know, we got to talking about how interesting it is that certain things are not in quick look. And I think it's, and again, in case people don't know, and I, and I know that I've taught people this recently.

**[`17:36.780`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1056.78)** Quick Look is where you select a piece of media and just hit your space bar. And if it's a movie file, it'll start playing. If it's a still image, it will just open up and show it to you. Um, I tell you one thing that's actually really cool if you're not into the whole, you know, aperture light room thing, is you can open up, you know, 20, 30, 40 still images in quick look. There's actually a little button, then you click that, and you can see thumbnails of all the things you just opened.

**[`18:03.540`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1083.54)** There's a lot of ways to use Quick Look. Um, very interesting. So you think it's very significant that the things that are not showing up in Quick Look now very well may drop support in the future. Absolutely. I mean, not very much made.

**[`18:20.940`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1100.94)** The support will go away in the future. It just when it will go away is the only thing we don't know. So, like, for example, and I'm going to, I'm just going to double check this while we're sitting here because that's, that's the way I can save you a little time.

**[`18:33.540`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1113.54)** The only things that will work going forward. MOV with H 264 or MOV with ProRES. That's it. That's it. So no AVIs. No AVIs, no animation Codec. God, no. And no Codex from 3rd parties. At this point, AV Foundation Codexer only can only be added by Apple.

**[`18:56.820`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1136.82)** Hmm. So there's no way that somebody... I'm sorry. I've talked over you. I'm sorry. No, I'm famous for talking over people. What do you think of that as a developer and a user? It happens. I mean, change changes inevitable. Long said, the only consonant is change.

**[`19:15.120`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1155.12)** So, you know, get used to the fact that things that you rely on tools like QuickTime player 7 that I still rely on every day are eventually going to go away. We'll find other alternatives. We'll, you know, we'll convert media. With Mavericks, Apple introduced a new feature for Quicktime Player 10 that if you open one of these legacy MOV codex, it will automatically convert it to a modern codec.

**[`19:40.140`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1180.14)** Um, and that was a new framework added simply for that transitional purpose. So I think we got to take it very seriously. If you've got MOV with anything but MPEG 4 or H264 in it, or you've got anything other than MPEG 4s and MOVs with prores or H264, plan a transition strategy because you will need it not necessarily tomorrow, but you will need it sometime.

**[`20:05.040`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1205.04)** Very interesting. I did not realize that. I mean, I have noticed. You know, I make a lot of animation Kodec movies that I kick out of After Effects and laying in my final cut 10 timelines. So I should probably start moving that stuff to Pro Res 4 by 4, huh?

**[`20:20.460`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1220.46)** In fact, if you opened one of those animation files into QuickTime Player 10 today, it would automatically convert it to a pro race 4 by four. interesting. Man, I, you know, part of the reason why I love doing the shows. I learn stuff every day.

**[`20:34.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1234.26)** I was worried I used to love with the digital production buzz and before that DV guys is because you'd learn so much. Yeah, absolutely. Absolutely. Now that was weird. I just tried to open an animation Kodak movie, and what I thought was Quick Time 10, and an old gray soundtrack pro interface just opened.

**[`20:54.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1254.00)** Something is hijacked, the... I have no idea what just happened. Don't say, close that. Good grief. MP4, open with QuickTime Player. Yeah, there we go. So it's it's transcoding it right now is what you say. Yeah. Interesting. Wow. Okay, so that's AV Foundation.

**[`21:15.120`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1275.12)** Definitely the future. And another thing, like as a real life editor, what you, as a real life editor. What we're seeing is that, to me, one of the biggest benefits is I can actually take a frame from my timeline in QuickTime 10.

**[`21:31.200`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1291.20)** I can export that as a frame. And when I fold that back down into my edit, I can, if I want to, and yes, there's other ways to do this, but I can, if I need to, make that a match frame edit. Because the gamma doesn't get all jacked up like it did in Quake Time 7.

**[`21:47.580`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1307.58)** That's true. The, the, the, the color management support in AV Foundation is, is, well, it's, it's there from the, from the start. Well, no, it was in QuickTime Player, and if you stayed within Apple's ecosystem and only Apple's ecosystem with the right preferences set, the gamma wood match.

**[`22:04.740`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1324.74)** But if you went to premiere or something like that, premiere did not support Quick Times color management. Um, color sync. That the term, right? The other thing that's the other thing that's happened too is a lot of what was in quick time has gone into other parts of the operating system.

**[`22:18.900`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1338.90)** So all that interactive stuff has gone into, Oh, I should have should have got this clear in my head before I started the sentence. Um, It's, it's, it's the part of the operating system, courts composer, courts composer. Right. And so that's that's a modern way of doing interactivity for apps and that's the foundation of all of the noise industries and ripple training effects for Final Cut Pro 10.

**[`22:43.740`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1363.74)** They're all based on courts composer. Yes, yes, yes. Actually, you know, I had, um, I had Nicholas Bond from FX Factory on the show a few weeks ago, and we talked about that. Yeah. Great guy. Yeah, I missed him like 3 times at NAB and I finally, we were finally able to chat a few weeks ago.

**[`23:03.420`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1383.42)** All right, then the next thing that I want to talk about is the metadata story, because again, the reason your name comes up all the time in this show is when I try to explain to people that, you know, if you know what you're doing, and if you are looking toward the future, metadata is a huge part of that.

**[`23:22.800`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1402.80)** You cannot deny that, you know, video and film production today is totally different than it was even 5 years ago. Yep. And, um, like you said, the 1st sidecar file you ever created was a piece of paper in a baggie with a tape.

**[`23:37.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1417.86)** Yep exactly.

**[`23:40.920`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1420.92)** And luckily, we have computers now that are keeping some of that information for us. Indeed, indeed. And this is, I think, where intelligent assistant has done so well because you guys are really taking advantage of some of those things and some of the products that you're dealing with.

**[`24:00.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1440.06)** Yes, yeah. There is a common theme about in all of our apps, about the metadata, either translating it between apps or reporting it or using metadata, say, to merge clips and to promote IXM or metadata into something that's readable. So yes, they're all focused about metadata and almost nobody knows truly what meditator is. And it's not complicated.

**[`24:22.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1462.86)** The classic explanation is as unhelpful as it possibly can be, and then that is, metadata is data about data, and that's about as helpful as an accountant. Well, I don't know. Sometimes accounts are very helpful, but yes, I understand. Well, it can be accurate without necessarily being helpful.

**[`24:42.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1482.00)** Most people, the easiest way for most people to understand metadata is log notes. If you've been making log notes or applying keyword ranges in Final Car Pro 10 or making subclips in classic NLEs, If you've done any of those things and put a name on it, then you've invented metadata.

**[`24:58.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1498.26)** Now, a lot of metadata comes free. I mean, the source metadata from the camera. So the information about the codec, when it was recorded, what the camera was, you know, serial number, the in the red footage, the color settings and everything is all part of the metadata.

**[`25:11.700`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1511.70)** Um, and that's what I call source metadata, but what we would mostly know as um, as log notes would be what I'd call added metadata in my spectrum of 6 kinds of metadata. I... There's 6 kinds of metadata? I, I, yes, in, in the sort of schema that I, that I've, um, I've sort of generated for myself.

**[`25:31.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1531.26)** Yeah, there are six. There's the source metadata that comes from the camera, added metadata, which is, with human intervention, derived metadata, which is Google, say, for example, taking a GPS cordon and telling you what business is at that location, that would be derived metadata.

**[`25:46.440`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1546.44)** Inferred metadata would be that if you knew the location was a church and it was a Saturday afternoon. You could probably reasonably infer that this was a wedding, um, and you could then imply any, was it a wedding algorithm or processing that might be necessary?

**[`26:03.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1563.00)** And they're the foremost common. And that were the 4 that I came up with 1st. And then I realized over time that in fact, there were 2 slightly more esoteric. Oh, um, um, a computer generated transcript would be would be derived metadata as well, whereas a human and a transcript would be would be added metadata.

**[`26:20.220`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1580.22)** So we have this spectrum. The other 2 are what I originally call something like visibly obvious but invisible to the computer metadata. And that's useful metadata like science inside the photograph or dates on the photograph or the fact that people are wearing certain clothing in a certain location.

**[`26:38.880`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1598.88)** So you can use that metadata to correlate with other metadata and build a bigger picture. Like correlating your foursquare check-ins with your tweets and your Facebook updates to spy on you and stalk you. Okay. By my records there's one more. There's one more and that is transform metadata.

**[`27:00.240`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1620.24)** That is metadated that takes the source, whatever, and transforms it into something. Most obvious would be a flat image with a color lookup table. So the transformed result is the color lookup table. But we can really go back to things like a motion project, an emotion classic motion project in the old motion, was both a motion XML file, but it was also a quick time movie file with a quick time interpreter.

**[`27:24.180`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1644.18)** So, in fact, it was really just a set of instructions to transform the source media into the final result. And technically, if you really want to go down this path a little too far down the rabbit hole, every edit that we do is really a set of transform metadata to transform those original clips into something finished.

**[`27:41.160`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1661.16)** Yeah, no absolutely. I mean, that is what we do is we reorganize ones and zeros to tell a different, more concise, hopefully, story. Yeah, yeah. So that's my that's my spectrum of metadata. and that's the way I think we will find them very useful.

**[`27:55.320`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1675.32)** At the moment, we're really focused on source metadata, and in production, most people think about source metadata as the technical stuff from the camera, and that's great. That can be used to automate workflows, based on parameters will automatically transcode it to other things or move it to here based on that source information.

**[`28:11.460`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1691.46)** But as editors, it's really the derived, inferred, but added metadata that will become important. Yeah, I think the added is where is where most people stop, is they're thinking about that. You know, what do I need to do to log this? I mean, so often, you know, and this is where the Philip Hodgetts, let's log everything, um, method, we must hold on to this.

**[`28:38.580`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1718.58)** And I think that unfortunately, more and more people are foregoing the concept of logging while you're shooting. I mean, I can't tell you how many times I will get a card of data. and they'll say, yeah, just go to the last take.

**[`28:54.900`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1734.90)** Yeah. You know? And it's like, uh, yeah, maybe, but I'd like to know where the 3rd take started because I might want to pull that one word out and fly it in because you mush mouth the word in there. Can you just tell me where that started?

**[`29:10.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1750.02)** Well, it's before this one. Well, thank you. Yeah. Brilliant, you are. Marky broadcasting just did a survey. You may have seen that publicized around the place, short survey for winning a whole bunch of apps, including a year subscription to Lumberjack. And in that, one of the questions that we had asked was whether or not people used any sort of on location or real-time logging while they were shooting, and it was like 2% or 3% of people out of the 1000 respondents did actually do any on location logging.

**[`29:45.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1785.06)** It's astonishing. And I think... Well, there haven't been there haven't been any good tools for it. I mean, pen and paper for on location logging is a solution, but the chances of that paperwork actually getting to the editor are somewhat remote. The fact that the editor assistant can actually read them would be bothered to read them and we've bothered to enter that metadata instead of just starting from scratch themselves.

**[`30:09.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1809.06)** I think is a reason why people haven't done this. And it's not until we get modern tours like lumberjack system or prelude live logger, that really there is a way for people to log things electronically for non-scripted. I mean, we've had movies late and the like for scripted for some time.

**[`30:24.600`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1824.60)** But for non-script, there haven't been any really good logging solutions until, you know, quite recently. Okay, so let's talk about, you mentioned, uh, uh, what did you just mentioned, uh, in the Final Cut world, was it producer's best friend? I just mentioned lumberjack system, but we have a lumberjack.

**[`30:41.400`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1841.40)** Yeah, yeah, yeah. No, that's what I meant to say. So walk me through if you want. Walk me through how, and I realize this is a very visual thing, but let's talk about it at, at a, the 30,000 foot view, how, how lumberjack works for the 10 people that haven't seen you demo it somewhere.

**[`31:01.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1861.86)** We still there's only 10 people.

**[`31:06.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1866.06)** Essentially, lumberjack system lets you log on the location by simply tapping checkboxes on and off. It's that very, very simple process. You tap a checkbox on for who's on camera when they leave camera, you turn it off again. Somebody else comes on camera, you turn the checkbox on.

**[`31:22.200`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1882.20)** Likewise, for locations, for activities, and we have a column called other keywords, which is where I generally track the content of an interview or something like that. So it's in operation, it's a very, very simple tool. Just tapping checkboxes on and off.

**[`31:37.680`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1897.68)** It really doesn't get any simpler than that. What happens then is that the media gets back to the editor into Final Cut 10, they export an XML to our lumber yard application, going to the theme, because, you know, a lumberjack is a logger.

**[`31:51.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1911.06)** So the logging theme is kept up with the lumber yard. I hate to admit this, but it took me a long time to figure that out. I'm a little surprised about that. But I mean, not just with you, but a lot of people don't really get that pun straight up.

**[`32:06.120`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1926.12)** So I generally tend to make sense. It's very important to say it out loud. I think there are many times when we end up being more too smart for our audience on occasion. Yeah, there's a funny story behind that, but that's for another time.

**[`32:21.900`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1941.90)** So you open up the XML of your event in from Final Cup Protein into the lumber yard application, and you choose the event logs out of the online database, and magic happens, and it's back in Final Cut Pro, fully logged folders for locations, folders for the keyword collections for people, folder for the keyword collection of activities, and folder for the keyword collection for the other keywords.

**[`32:46.200`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1966.20)** Now, if that's all we did, and I think that's pretty amazing because you can have fully logged footage less than 2 minutes after you finish ingesting. literally. I mean, I'm not, that's 120 seconds. I'm not using literally as figuratively. I mean less than 2 minutes after you finish ingesting.

**[`33:02.400`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1982.40)** 3 or 4 if you have to make multi-clips. Did you see just recently, I think it was this week. There was a news story that Miriam Webster has redefined the word literally to include figuratively? That's why I made the point. Because so many people in pop culture are using it wrong.

**[`33:19.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=1999.86)** Anyway. Go check your dictionary people. So we can also do one extra thing. One of this piece of the lumber yard magical lumbar system magic is that there are simple checkboxes in the lumber yard interface. And so you can take the, um, the material, the log ranges, and we can make a string out of those logged keywords.

**[`33:39.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2019.00)** So if you've got a documentary and you want to pull out all the keywords from all of your interviews and into ones into one string out, right, which is not really an edit, it's just a rough string out, but it's the sort of thing that an editor would do.

**[`33:52.800`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2032.80)** Well, we do that for you. And every time somebody comes on camera, we put a lower 3rd because, hey, metadator, you gave us the name in the lumberyard logging interface, why wouldn't we use it into a title when we come to Final Cut 3?

**[`34:04.500`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2044.50)** That way the editor doesn't have to guess on the spelling of that name or who's on camera? Well, and it's actually making a lower 3rd using the title tool. Yes. Oh, grief. Yep. Remembering, of course, that we use a very simple title, but if you go into the timeline index, select all titles and just rag a new design of your own choosing on top of those titles, you'll replace them and update them to your design instantly.

**[`34:29.220`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2069.22)** I love the timeline index. Yeah. Oh yeah, yeah. And producer's best friend is just a timeline index on steroids. Right. So, and and the interesting thing about lumberjack, and it's the, um, you'd have heard me say right from the very get go that I've never come across a better logging tool than Final Cut Pro 10.

**[`34:48.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2088.06)** And for the last 2 years, I haven't logged anything seriously in Final Cut Pro 10. I've just been using lumberjack on the shoot. Circumstances came about that I needed to log material that was already had already been shot and not locked. And I realized that compared with lumberjack, um, Final Cup Proteins locking was quite clumsy.

**[`35:10.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2110.26)** Yeah. Instead of checking that checkbox on and off, I would have to go at an endpoint, an outpoint, command K, type the 1st couple of letters or use the keyboard shortcut for the keyboard range that I wanted to apply. It's about 5 steps versus one.

**[`35:25.800`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2125.80)** Right. So, so we built an app to log already shot footage, which I thought was impossible, and I thought would be better done in Final Car. It's only when I tried to, I went back to, to try and use Final Cut after using lumberjack.

**[`35:38.880`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2138.88)** I realized just how easy and simple lumberjack is. And how, excuse me, again, I might be just being the dumb guy in the room. It's lumberjacked. does lumberjack have to work with time coded media? No, no, that's that's the nice thing about it.

**[`35:55.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2155.26)** I have to admit, this is an idea I stole from Adobe's on location, now dead on location tool. No, we coordinate by time of day. The great thing about digital files is that they all have a creation timestamp on them that we can access.

**[`36:09.060`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2169.06)** And of course, metadata? Absolutely. Yeah. And real-time logging is in real time. So we have this commonality of time of day. And of course, because we don't get this accurate every single time, as I learnt in the field myself. We have an offset inside the lumber yard interface, so you can change, you can offset to match a strong recommendation that the 1st shot of the day is of the logging interface, so that the time of the logging time is matching the shoot time, so you can see any offset.

**[`36:39.840`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2199.84)** I've had to set up to a 99 hour offset on the shoot that I did not do, but I edited.

**[`36:47.820`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2207.82)** I was gonna ask how much you can offset for it. It looks like this one thing in the user interface here. I'm looking at it says like it's 120 seconds, but you can do more than that if you need to. In the logging interface, that's the back timer in the logging interface.

**[`37:00.660`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2220.66)** In the lumberyard merging application, you can actually set the offset between the media logs, the media times and the log times up to 100 hours. But the feature that you're talking about is this very 1st very, very, very 1st day I used lumberjack to log.

**[`37:15.840`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2235.84)** I realized that I couldn't keep up with what was happening in real time. Somebody would come on a shot. I may not notice for a couple of seconds, I'd have to add their name. So I realized that we needed the ability to log in the past.

**[`37:28.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2248.26)** So we built in a time machine. And so you can just go back in time 30 seconds or 40 up to 2 minutes and say, right, I'm going to log this keyword from 2 minutes ago or 30 seconds ago or 10 seconds ago.

**[`37:40.860`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2260.86)** I habitually say in 102nd mode, so I've got 10 seconds of thinking time before I have to turn a keyword on or off.

**[`37:48.360`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2268.36)** Very cool. I did not realize you were using time of day for that. brilliant. Yeah, it's, it, yeah, like I said, I totally stole the idea from Adobe. When I saw a demonstration of on location and they were, they were logging stuff without connection to the camera and it turns out that then they would hook it up with the camera by time of day.

**[`38:05.580`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2285.58)** They were doing it relatively simply. They were just, they were saying, well, if there's a common media time with the time we make this log, then we'll just put that metadator on the entire media file, whole file. And that's, that is the problem I find with most of these logging tools, is that they don't really provide you with ranges in the media.

**[`38:22.440`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2302.44)** And if I had a criticism for prelude life logger, is that it's creating markers of a fixed time duration, split around the moment you hit the button, so everything is a 42nd or a 62nd sequence or a string out, well, if you do a string out, you've got string outs of 4 seconds.

**[`38:37.440`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2317.44)** you haven't got string out of real-time ranges that associate with action. So I kind of think we've done a better job than Adobe, but I could be a little biased. You might be, but I think you're right. I mean, let's face it.

**[`38:50.820`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2330.82)** I love what Adobe's doing and anything that helps people get their logging done earlier and easier. I'm a big fan of that. So from that respect, I am a fan of Pregude Live Logger and Prelude. Right. Yeah, I'm totally, I'm way more interested in lumberjack now.

**[`39:07.980`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2347.98)** Very cool. Yeah, it's it is really, it's it's so terrific to be able to come back from a shoot. simple little things. Like my friend Marlon, Marlon, does some cooking shows for her from time to time. So for Thanksgiving, I chocked 2 cameras and an H one for record audio, and I thought, what would happen if I said, throw all of this into one multi-clip?

**[`39:33.420`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2373.42)** It was shot, shot, you know, segments were shot every, you know, as the action progressed, and then there was a 2 hour break while I went home. There was 5 hours and a 5.5 hours of material, Final Cut Pro made that into a multicam in about 4 minutes.

**[`39:51.000`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2391.00)** So, so you're you're taking, you, uh, I actually did a tutorial about this. I actually learned about this on when I was at NAB. You do want to you want to give things a camera angle and sort and sort by the camera angle, so everything that's camera angle A will be on one track in the multicam editor, right?

**[`40:11.040`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2411.04)** Yep, although Final Cut is smart enough to know that if you don't give it a camera, an angle, if it's the same camera name, it will use that instead. Okay. So you have all that. then you have your 2nd angle. Yep, and then your audio.

**[`40:23.700`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2423.70)** Yeah, I'm actually, there's a, if you go to lumberjack systems.com under the user stories, there is an example of exactly this discussion. That is an example. Well, you send you then send that to Lumberyard because we support multi-clips. and you come back with a timeline that is just the string outs of the good parts of the edit in as multi-clips in sequence.

**[`40:46.800`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2446.80)** Wow. Now I can start editing. Now I can start doing the thing that I'm paid as an editor to do. Well, not paid in this case, but... You know, it's interesting. I got a tweet a while back from somebody who listens to the show.

**[`40:59.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2459.64)** And frankly, I love the fact that anybody listens at all. So thank you people for listening, but I'm always amazed at the number of people that I hear who say, oh, I don't use Final Cut. I don't even have a Mac, but I listen.

**[`41:13.080`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2473.08)** I'm always interested by that. But one guy said to me, he goes, you know what? You keep going on and on about all these things that make the assistant editor's life easier.

**[`41:27.600`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2487.60)** And he says, I don't care. I'm an editor. I'm like, wow, okay, so you're kind of lucky that you get to work that way, but I think most people don't. Yeah, well, Apple say there are there are at least a 1000000 seats or a 1000000 sales, a Final Cut Pro, 10. As I referenced earlier, there are less than 25 and a half 1000 professional film and TV editors in the country and probably fewer than half of those have any assistance.

**[`41:52.200`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2512.20)** Right. You know, we're really talking about the sort of people who are working on fairly major motion pictures or high-end television that have assistance. And relatively speaking to the incredibly large number of people who are using non-linear editing as part of their work life.

**[`42:06.900`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2526.90)** It's a very small percentage. And so really it's not so much that we're making the assistance life easier because in the most case, there is no assistant. The editor is the assistant. It's the editor that does the merging of clips. the editor that does the synchronizing.

**[`42:20.220`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2540.22)** unless you're on that really high end production. It is the editor that's doing the work. And in that case, you know, having, having something like lumberjack that lets you get editing straight away within 2 minutes instead of having to spend half a day or a day logging and then start, then find your piece, your, your log material and make a string out, to me, that, the biggest benefit of that is that you have more time to do that creative work that the editor is paid for instead of, you know, the drudgery work.

**[`42:45.420`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2565.42)** My whole, my whole focus, you know, with, with predator, with, um, 1st cuts, you know, the, all of these is to take get rid of that drudge work as much as possible and let the computer do that. They're very good at boring, repetitive work, whereas humans are not so good at boring, competitive work, particularly creative editors.

**[`43:03.360`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2583.36)** I mean, if you're there as an editor, you're being paid presumably for your creative and storytelling skills, not your ability to select clips and go synchronize. Yeah, yeah, yeah, yeah. Definitely. I love that. Yeah, I'm going to have to give this a try.

**[`43:17.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2597.64)** I have a client that I think that this would work quite well on. going to have to. And I also love the numbers that you're talking about. You know, a 1000000 copies of Final Cut have been sold. That's what they announced it.

**[`43:30.600`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2610.60)** That's what they announced NAB. But they also, you know, wink, wink, nudge, nudge. We know you're installing those on more than one computer. Okay. Presumably. And then there's the amazing, ridiculous government numbers that come out every year. And frankly, I look at those numbers.

**[`43:50.760`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2630.76)** I'm like, wow, can people live on that much money?

**[`43:54.780`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2634.78)** Really? Where do all these editors live?

**[`43:59.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2639.64)** Well, I mean, of course, the future is those editors will live in low, in low price locations, and we will all work remotely using Adobe anywhere or avid everywhere. and their sphere product. I mean, and that will automatically go to the lowest price territory.

**[`44:17.820`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2657.82)** So, you know, you set your farm up in Montana or move to India. Mumbai. Yeah exactly. Yep. And because that's where it will happen. You know, Montana or Mumbai. once producers get used to not working in the same room and I already know a lot of my friends who edit and do motion graphics who've never met their clients physically.

**[`44:40.440`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2680.44)** Then once the infrastructure is there, why would, say, NBC fly a couple of 100 editors and support personnel to the Olympic Village du Jour, when they can stay in their own home and work on the same project without any additional expense to NBC?

**[`45:02.220`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2702.22)** Exactly. Let me ask you about that. Much bigger thing. I was just joking earlier about you're the one person I know with a shorter commute than me. You work out of your house, correct? Correct, yes. Do you, uh, a good friend of mine, Carl Olson, who was on episode one of this show, and I used to be on his show, was just tweeting some photos of his new office space over the, uh, yesterday, and he has recently moved his, his video business.

**[`45:29.880`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2729.88)** He has a couple of businesses, but he moved his video business out of the house. And he and I were talking about it and he said he missed the camaraderie of working with other people. Do you uh, do you ever feel like you're getting a little cabin fever?

**[`45:45.420`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2745.42)** Not really because I get out of the of the apartment slash office a lot, but I also work with my husband. So, you know, Greg and I are both working together. So if we need to talk or we need to um, consult with another colleague about an opinion on something, well, we have that right available to us.

**[`46:04.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2764.02)** So, and we do take advantage of the fact that Burbank is a really great walking town, and so we can walk down to a restaurant on the rare times we eat out, or just go for a walk to get out of the apartment.

**[`46:16.500`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2776.50)** Right, right. Yeah, no, it's, uh, you know, I, as an editor, you know, I work in a small facility, we have, you know, 3 or 4 suites, and and I very much thrive on the ability to walk down the hall and go, hey, can you come look at this?

**[`46:30.600`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2790.60)** I want another set of eyes on this. But, you know, we also have that with the internet. Yeah, it's an interesting, it's an interesting discussion to have, and I don't know that there's a short answer, and I think that different people see, you know, see the problem or see the experience differently.

**[`46:48.840`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2808.84)** You know? Oh, indeed. Definitely to think about. I think just that an editor has the opportunity to be somewhere other than a fairly expensive dedicated space with a lot of fairly expensive ancillary equipment. That is incredibly freeing and a real change. Now, you can't finish, you know, on a laptop on the beach because we should calibrate it.

**[`47:15.120`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2835.12)** But for editorial work, you know, why ruin a good day at the beach with editing, I know, but still. Or, or in my case, why ruin a good edit session while going to the beach, but... Yeah, right. Oh funny. Okay, so what else is new that you'd like to talk about?

**[`47:36.360`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2856.36)** I'm very happy we had. I had this conversation with Lumberjack. I've seen you demo it in person. I've seen other people talk about it. and I actually learned something, so this was very fruitful. What people might realize is just how broad the application for lumberjack is.

**[`47:52.140`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2872.14)** It's not just for reality and documentary. Imagine that you're a confidence videographer, for example, and you have that inevitable, oh, we need the highlights of today for tomorrow morning. Yep. Well, with lumberjack, iOS lager, we have, it's not been submitted to the store yet, but will be when Greg gets back from Australia.

**[`48:10.920`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2890.92)** We have a version that works on the iPhone and we have just implemented, we took out our star rating and we've implemented favorite and rejected to a better match Final Cut Pro 10. So for example, you're a cameraman, you're on a tripod, your phone is sitting on the table down the front, and the speaker just finished about 30 seconds of the best wisdom you've ever had.

**[`48:31.260`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2911.26)** You've got your backlogger set in 30 seconds. You just tap favorite and it's done. I mean, we've just logged a 32nd range of favorited material and Greg's adding to Lumberyard the ability to do a string out of favorites. So ingest all your material, run it through lumberyard.

**[`48:48.480`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2928.48)** Now you've got the favorites from the entire day from all the sessions that were shot in one string out ready for you to do the magic and it's only 615 at night. It's not 3 AM. Yeah, yeah. And not only that, you can you could give this app, I presume, to your client and say, look, when they say something important, hit this button.

**[`49:09.120`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2949.12)** absolutely. Absolutely. Any number of people can concurrently log the same material. Oh, brilliant. Because the way Lumberjack works is it's going to the cloud? Is that correct? Correct. The iOS logger logs it locally to the iOS device initially. So you can, that was largely so we had a way of logging when the internet is not handy because apparently it's not ubiquitous everywhere in the world.

**[`49:36.480`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2976.48)** So, so, yeah, so it logs locally and then updates to the cloud at the end. The online logger updates progressively as you shoot.

**[`49:47.640`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=2987.64)** Brilliant. Wow. Okay. This actually, this is something that I deal with all the time. Um, quite often. I be like at a conference. And although I'm doing mostly like a candid module that plays at the end of the event. A lot of times, more and more, people want to integrate in sound bites from the from the main stage.

**[`50:10.920`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3010.92)** Plus, of course, if you log, the content. You can provide a whole lot of additional value at the end in subject-based edits for almost no effort. Right. Right. If you can, if you have somebody that can keep track of that. And it's not hard.

**[`50:27.660`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3027.66)** I mean, really tapping these buttons is just really so very simple. Yeah, if you're carrying a camera on your shoulder, no, you can't do that. If you've got a boom arm that you're supporting, no, you can't, that's not right. But if your camera's on a tripod, there's no real reason why that you can't be logging it, if it's, particularly if it's a conference, which is not exactly the most active work for a camera person.

**[`50:54.540`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3054.54)** Yeah. And again, lumberjacking sports. So you shoot, there are a lot of high school even shoot their their practice sessions. Well, if an assistant coach or one of the team, the kids that want to hang around with the team but aren't actually on the team, they have that logged.

**[`51:10.980`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3070.98)** Well, immediately the coach can have a string out of all the plays by a particular player or all the instances of a particular play in timelines ready for review. Again, almost within 2 minutes of ingesting the material. Yeah. No, I mean there's 1000000s of things.

**[`51:26.460`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3086.46)** Even on the website here, you have, for worship, for education, medical, legal, there's plenty of ways to use this. Yeah, and to me, it brings together, lumberjack brings together everything that I've worked on. It brings together the metadata and the this idea of moving it earlier in the process and using that metadata to create something that helps the editor in the string outs and the logging.

**[`51:49.140`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3109.14)** So to me, to me, it's, it's, it's really exciting because I think this is the, the thing that I have spent my life waiting to do, or as I like to say it, I finally worked out what I want to be when I grow up.

**[`52:01.500`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3121.50)** Just in time. Yeah, yeah, I mean, I'm almost 60. So I guess I should probably work it out by now.

**[`52:09.480`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3129.48)** Okay, so now that's only a number. I mean, in my head I'm still 24. Exactly, right, right, right. So I noticed, I think one of the most impressive things that I saw at NEB was Michael Garber's Sink and Link demo.

**[`52:25.560`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3145.56)** Yeah, I've totally stopped demonstrating sync and link because Sam Misman and Michael Garber both demonstrated much, much better than I do. I suspect largely because they use that in their workflow every day, whereas I don't. Right, right. Sometimes it's it's funny because a lot of the tools that we've got are tools that Greg and I don't use.

**[`52:44.940`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3164.94)** I mean, I have never been in a position where I need a change list. as have probably 99% of those 1000000 people, 99.99% of those 1000000 people. Right. But I'll cut 10 users. But we make the change to this tool that makes Final Cut 10 work on a movie and Premier Pro as well, just by the way, the same algorithm just with a different set of in and out.

**[`53:05.760`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3185.76)** These, these are tools that Greg and I don't, don't use sync and link likewise. I mean, producer's best friend we do use because we generate reports for ourselves. In fact, the genesis of that particular tool, a sequence clip reporter, was an internal tool that Greg created for his own use because it was hard to read the XML back into real data.

**[`53:25.140`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3205.14)** Right. And same as 10 to 7. 10 to 7 was until the Greek created very early when we 1st got access to the XML in Final Cut Pro 10. It was in the initial beta, it was Final Cut 10 XML out only.

**[`53:39.300`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3219.30)** So in order to get some experience, Greg built a very crude version of 10 to 7. Um, Not realizing that 10 to 7 and he didn't even think it was a product that would be worth selling, nobody, why would anyone want to go from 10 back to 7?

**[`53:52.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3232.02)** Everyone, we all know why everyone wants to go from 7 up to 10, but nobody. why would anyone? So fast forward 3 years, 10 to 7 is now our most profitable product ever. Really? I had no idea. And the sad thing is, we don't really know why people are buying it.

**[`54:08.460`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3248.46)** Well, I wonder, you know, what would be really interesting if you could, if you could pull those people and say, honestly, how often do you use it? We got some insight from the survey that was just completed. We do think a lot of it is to get back into the adobe world and we spent a lot of effort on both 7 to 10 and 10 to 7 to support Adobe's slightly quirky version, a final cut 7 XML.

**[`54:33.180`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3273.18)** Perhaps individualized version. Adobe have tended to have taken the Final Cut 7 XML and extended it in their own ways for good reason. So we make we have spent a lot of extra effort to make sure we support that as near as we can.

**[`54:48.780`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3288.78)** But, of course, media is not always compatible between the apps and we can't do much with that. Yeah, not at all. Anyway, Philip, thanks so much for taking the time to do this. I really appreciate it. And I guess my skittish nerves were unwarranted.

**[`55:05.280`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3305.28)** This was very pleasurable. Thank you. I'm so glad I didn't scare you. If people want to find out more about intelligent assistants and follow you. How do they find you on the internet? Um, my blog is where I do my my scatterbrain thinking that's at philiphodricks.com.

**[`55:22.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3322.02)** I'm very creative on that. Intelligent Assistance. taligentassistance.com and lumberjack system is at lumberjacksystem.com. Yeah, actually real quick, I noticed that why, why, why did you decide to make lumberjackets on URL? Um, we actually made it its own company. It's complete, it has a completely separate identity from intelligent assistance.

**[`55:42.780`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3342.78)** Intelligent assistance because of history, has more than just Greg and I involved. And they wouldn't, you know, the other partners were not involved in the development of lumberjack. And it's it's different. Lumberjack system doesn't really fit with the range of products that we have in intelligent assistance.

**[`56:01.380`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3361.38)** Translation and reporting and other tools. Intelligent assistance makes tools for final cut, 7, Final Cut Pro 10, and for Premier Pro, whereas Lumberjack system is purely a Final Cut Pro 10, focused application or system. It just ultimately made more sense to split it up.

**[`56:20.040`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3380.04)** Interesting. Yeah, I'm going to have, I'm going to have to give it a try. It's very, very cool. It is very very cool. All right, I know. I may be immodest in saying that, but I'm so excited about it. As I said, it's a thing that's going to keep me going for the next 20 years.

**[`56:35.700`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3395.70)** It comes, it totally comes out in your passion and it's really interesting when you find a point in somebody's life where they go, click. This is I, this is it. And it's very apparent. So you can tell that you are passionate about the logging process and you've been finally being able to create the thing you've wanted all this time.

**[`56:55.200`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3415.20)** absolutely. The thing that I needed, like all good software, comes out of a personal need. Yep, that's it. All right, Phil. Thanks a lot for your time. thank you So there you have it, Philip Hodgetts. You know, I've said before in the past, he really is kind of, what am I calling this episode, the king of metadata?

**[`57:14.520`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3434.52)** He was the 1st one that made me really start thinking about metadata. And he's been a very clear, he's had a very clear view of it all along. And it's been very informative to watch him and to listen to him. And I got to say, you know, and I've said it on the show, that there have been times where I'm like, huh, yeah, Philip, give it up, but he was he was right on all along, and I appreciate, I personally very much appreciate what he's done for our community.

**[`57:44.940`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3464.94)** So that's it. That's another episode. Coming up later in the week, we're going to talk to Adam Pariso, and Adam is an interesting guy. He works for an airline up in up in Texas, not Texas. the other the other big appendage to the United States, Canada.

**[`58:02.340`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3482.34)** He works for an airline up in Canada, and he gets to travel all over the world shooting, I don't know, about all over the world. He travels a lot and he shoots stories for their airline. So you'll hear all about that on Friday.

**[`58:16.020`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3496.02)** So that's it. Oh, actually, one last thing. Today is Monday. Okay, I got to get some dates here. Let me get my calendar out here. Uh, da, da. Okay, so here's the low down. You're listening to this on Monday, uh, or you're potentially listening to this on Monday, August 11th.

**[`58:37.560`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3517.56)** On the 14th, this coming Thursday, I have been invited to be a part of the Final Cut 10 virtual users group. And that's hosted by Pixel Corps, with Alex Lindsay and Mark Spencer and Steve Martin are going to be there. I'm going to be there.

**[`59:00.600`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3540.60)** I'm a little confused as to who the other guests are going to be, but I've been asked to come and participate and I'm very excited to do that. Please log on, find it. I'm sure it's findable. I don't know exactly what time it is.

**[`59:14.100`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3554.10)** I think it's something like 6 p.m. Pacific time on Thursday, August 14th. Um, So, please check that out. And send a little message. They have a great little message thing. So I would appreciate that. So that's it. We'll be back later in the week.

**[`59:35.700`](https://cdn.fcp.cafe/grill/FCG071-Philip-Hodgetts.mp3#t=3575.70)** Thanks for listening. Later, later.
