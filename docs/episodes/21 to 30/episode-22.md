---
label: Episode 22
---

# Episode 22

**FCG022 - Homegrown Plugins (feat. Alex Gollner)**

Software Sleuth Alex Gollner returns to The Grill to fill us in on his observations of the 10.1 release. We get into some heavy discussion about the plug in architecture in FCPX 10.1 and Chris reveals his first foray into modifying a plug in that had been made available by David Walsh.

---

## Download

- [MP3](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3)

---

## Featuring

- [Chris Fenwick](http://chrisfenwick.com)
- Alex Gollner - alex4d.com - @alex4d

---

## Transcription

This transcript was generated from the episode audio. Select a timestamp to listen from that point.

**[`00:01.520`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1.52)** hello. Hey, welcome to another episode of Final Cut Grill. This is 022, I believe. Yeah, 022. And uh today we're gonna talk with Alex Gollner. Now this is a long episode, so I'm not gonna belabor uh this intro um at all, but I w I do wanna say one thing about the iTunes.

**[`00:20.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=20.48)** Um I tweeted this the other a couple days ago and um you know You know, I really wish that there was a way to contact uh some of the people that are leaving comments on the iTunes uh for the show. You know, I I ask I ask about this all the time and I just gotta say, I'm like, I'm like really touched by some of the comments and I wish I could reach out to you personally.

**[`00:42.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=42.96)** So I'm going to ask you this. If you do go and comment, which I love, um, send me a tweet or or email me at the show email address, which is uh Chris at Digital Cinema Cafe, and just say, Oh yeah, that weird cryptic iTunes code name, that was me.

**[`00:58.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=58.80)** Um you know, unless you're gonna say something like really lame and then, you know, just keep it to yourself. No, I'm kidding. Um at any rate, uh, today we're going to talk with Alex Gollner. He was on, he's been on the show a couple of times now, and um uh it was great.

**[`01:13.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=73.68)** Uh that I I w I've been looking forward to getting Alex back on after the release of 10.1, if you remember, um, if you've been listening to the old shows, he was one of the first guests and uh, you know, we we were still speculating about what was gonna happen.

**[`01:28.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=88.96)** happen uh with 10.1. So um I will also let you know that um I I pushed myself a little too much on this particular um day that I recorded this and this was um I I got up really early and I did an early interview and then I did like a 12 or 14 hour day of work and then the very last thing I had this interview with Alex.

**[`01:50.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=110.88)** So if I sound kind of out of it, it's probably because I was. I was on location editing a piece for a client and uh I may have I may have overextended myself a little too much. So yeah, some of you have been saying, well, how how are you keeping up the schedule?

**[`02:04.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=124.64)** And I think the answer here is just barely. So at any rate, let's go to the interview with Alex Gollner. Alex? Hello, can you hear me? Yeah, can you hear me? Absolutely. So, uh, let me think. I can't do the math here. It is 11 p.m.

**[`02:22.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=142.80)** here. It's about seven a.m. there. Are you just getting up? Yes. Absolutely. It's seven in the morning, yeah. How's Wednesday going so far? Well, um, no I only got up te ten minutes ago, so uh yeah. Okay. You don't have any good intel for me yet.

**[`02:37.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=157.68)** Uh yeah, I can't tell you too much about the future. Something amazing's happened, but one of the things is that I can't tell people from the past. It's against the rules of time travel. Well the last time we were experiencing the future together it was the literally hours after the um the Mac Pro had been released and the and the Final Cut 10.1 and we had always said that when we both kind of got our got our bearings straight with 10.1, we were gonna get together and revisit our conversations.

**[`03:05.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=185.60)** Hmm. So yeah, I mean, um, I ha I have a little bit more to say about it, I suppose. Not I don't haven't haven't got me any of my usual big revelations in terms of uh nosing around and s and seeing what might be coming up afterwards.

**[`03:21.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=201.04)** Do you do you find it do you f do you do you feel a certain amount of pressure like people expect that from you, like, oh, I gotta go dig through all this code and figure out something cool to tell people. Well the weird thing is now on on previous versions I would um I would kind of hurry to do it, thinking, well if I don't quickly go inside and nose around and find out something that nobody else has found out, somebody else will and and uh they'll take over my

**[`03:47.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=227.04)** mantle of being the the biggest peak on the planet. The big investigator. Al although a couple a few weeks ago somebody did notice discover something quite cool to do with the preferences, uh kind of the secret preferences. Uh I love what did you see that? Explain that.

**[`04:01.520`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=241.52)** Who do you remember who that was? Um, I I'll have to go through back through my Twitter things because um the the shocking thing is that although I tweeted about it and followed on and found it interesting and uh passed on the blog post, I haven't got round to doing it myself.

**[`04:17.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=257.28)** I've been kind of doing other things. Um what somebody just I pointed out in previous uh blog posts that um you that there are some secret debugging type preferences in Spinal Cut Pro 10 but I couldn't get them to appear. And I kind of listed the text that nearly that it was in these dialogue boxes.

**[`04:37.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=277.28)** But I didn't never even thought to try and get them to work apart from doing the usual thing, which is of course like holding down the option key or the command key or the control key while choosing preferences, like the old ways of choosing, getting secret preferences to come up.

**[`04:50.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=290.16)** And I thought, okay, well, it's probably some bit of software that's only on uh um m Apple's own Macs or maybe some certain beta testers get to to have that spatial software and that preference only comes that way. And then this dialogue box, somebody found another way of doing it, which is to get the normal preferences dialog box and rename it to being something else and getting the debug preferences dialog box and renaming it to be what the current one is.

**[`05:16.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=316.24)** And that means and then the idea would be that file cut wouldn't know any better and just bring up the other one and then show it, which is a shockingly simple. I mean, that's the funny thing. Although you call me the biggest geek on the planet when it comes to final cut, I'm not doing anything that advanced.

**[`05:30.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=330.16)** I'm just holding down the control key and choosing show package contents and then kind of no nosing around inside. But uh and please and please know and I and I I would assume that you do that when I say that it is a compliment. No, that's fine.

**[`05:44.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=344.64)** I mean, I as I said, I'm just shocked that other people don't do the same, but um I'm I kind of yeah, it's a part of my online uh editing character. Well, I tell you, it's I find that this is a common um uh characteristic of genius is that most of the time people that are insanely intelligent don't realize it because to th to them it's just normal.

**[`06:09.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=369.28)** To you, that is no big deal at all. And I'll give you a good example. Last time we talked We were talking about all of the plugins that you make. And I still say, I'm always telling people, if you want to understand the ecosystem of the Final Cut 10 world, you need to go to Alex's blog and look at all of his free plugins because it's it it's the flavor and it is the um uh the genuine sort of nature of what the Final Cut 10 ecosystem has become.

**[`06:40.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=400.80)** There's, you know, people like you and all the people that are doing, you know, plugins for hire, but there are these incredible little little bits, and I've said it many times, one of my favorite ones of yours, and I use it all the time. As a matter of fact, I walked into one of our edit suites the other day and I saw one of our editors and he was he was keyframing grow and shrink in the timeline and I was like, dude, dude, go go to the plugins.

**[`07:08.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=428.00)** That little one there says Alex 4D, grow shrink, dry, and he was like, oh, yeah, I totally forgot about this one. I said, you can't forget it. And so like this is, it's this, it's the It's the simplest of plugins, but like if you lay out 10, 20 photographs and then you take Alex's plug-in and you drop it on them, it by default setting it it expands by about 5% for the duration of the clip, regardless of whether or not it has a dissolve.

**[`07:35.760`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=455.76)** And that's the most brilliant part about it, is that if you add a dissolve, you don't get the, you know, I'm halfway through the dissolve and boop, I'm starting to grow. You know, it it r it runs for the whole duration of the thing and it is the simplest thing and the hugest time shaver and I use it all the time.

**[`07:56.320`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=476.32)** Um no, I'm really proud of that one, but I mean I that's one of the one of my one of my own plugins that I use, which sounds to me incredibly egotistical. No, not at all. I mean I I you know I I have the same thing.

**[`08:07.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=487.84)** There's certain plu there's certain tutorials that I've done that I'm like, uh yeah, this is this is cool stuff, you know. Um, why do you say you're you're proud of that one? is it because you use it a lot or what? Well, it's the f the fact that um it's so simple and it's the kind of thing that although the weird thing about it, it kind of is it's kind of a bit avid-y, you know, that thing where it it depends on the length of the clip or what it does,

**[`08:31.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=511.44)** which is the way that um some avid titles and other things work, which I used to find um You know, you could control very complicated text animations and say the clip was uh was doing scrolling text and stuff like that. Right. And it seemed to me, although it makes sense to a programmer to say, hey, you just make it uh longer or shorter in the timeline, it speeds it up or slows it down.

**[`08:52.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=532.48)** But I think for editors it seems a bit kind of it's not the way it would be if it was maybe celluloid, because celluloid you can't just, you know, drag it and actually stretch it with your arms and just pull it apart to make something go more slowly or squeeze it together or as the metaphor broke down when it's a very So are you talking about the fact and I and again this is what I love about this show is we can like squirrel down and rat hole into the most

**[`09:16.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=556.24)** incredibly nerdy tiny little details. So once again, we're talking about Alex's Gross Shrink plugin that you can get on his on his uh website. And so so basically the way you're in your default settings, the way it it default um

**[`09:32.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=572.64)** when you place it on a clip, it's designed to grow the clip by 5%. Now I think what you're saying is if it's a short clip, by growing by 5% might seem like a fast move, but if it's a very long clip, you may the 5% may be imperceivable, correct?

**[`09:50.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=590.88)** Is that what you're getting at? Absolutely, you just can't see it. Right. Because that 5% is stretched over, you know, 5, 10, 20, 30 seconds, it's, you know, you you might want it but but it's totally adjustable. I can go in there and say, I want to start at minus 5% and finish at finish at 20% and then I'll have this, you know, 25%.

**[`10:10.320`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=610.32)** You know, and it it is it is adjustable, but I I think the brilliance is, is that you've done, you've set it up for what guys like you and I do. We're going to do a dissolved sequence of 20 stills and it's gonna be about three seconds apiece and 5% is about right.

**[`10:25.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=625.20)** I personally probably would have picked six, but that's okay. That's between, you know, whatever. But in its default setting, it's actually quite great. And then the thing that blew my mind, and I used it for like a week and a half before I even noticed, you know, this is just the way my eyes work.

**[`10:41.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=641.68)** I didn't even notice the little the little controller to say, oh, and while you're zooming in, zoom over to this guy's face. You know, and that little puck that you have in the in the UI, that that's that one's just like, I I don't even know how you did that, but it's very cool, and I use it all the time now.

**[`11:02.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=662.00)** Oh yeah, I mean the thing is that I kind of use it the most often thing I do is when I'm interview doing piece to camera and I want to cut out a central section and when I've zoomed in a little bit on somebody so I've got I've gone a kind of slightly slightly tight midshot and to a slightly uh uh loose close up.

**[`11:21.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=681.20)** And what I'm doing of course is I'm saying, okay, I'm gonna make it so that if when I do the cut to the transition I want to, I want to slowly zoom in on the guy's the bridge of the guy's nose or between the woman's eyes.

**[`11:31.920`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=691.92)** So I'm slowly pushing in. And it really you just don't see it because you're just kind of caught you're just connecting to the person and the emotion of what they're saying, which of course is what what we're doing. We want these uh we want the client to say, hey, that was a really good take.

**[`11:46.560`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=706.56)** Not Wow, that was an awesome zoom. Yeah, and th the what you want them to say it's a really good take and you just go, no, that was a really good six takes and you didn't realise that I cut all those different six takes together, but you think it's just one because that's my job is to make you think that essen essentially what we're doing is that um or somebody else shot it and as an editor I just picked the right take and then you just say, okay, go back and

**[`12:09.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=729.68)** watch it and then just say now every time you see an edit and they just go, now, now. Now. And then they're just like they're either being surprised that there are actual edits in this thing, which is the the ultimate hope for this sort of thing.

**[`12:24.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=744.16)** You were just a thing. You just said, yeah, I think I'll go, there are seven takes and I'll just pick five as the best and I'll I'll put that up there. And that's what the you Well I gotta t I gotta I gotta tell you, oftentimes I will uh I will um you know default to that.

**[`12:39.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=759.20)** I I actually have something to tell you. Just um just the other day I was talking with You know, I've been doing so many of these conversations now, and I apologize, I can't remember who it was. Um, oh, it was Cass Accalono, the NLE ninja, and he turned me on to, and I can't remember the guy's name, but I got it off of fcp.co and it's a a tra uh travel mat track mat plug-in.

**[`13:07.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=787.12)** Um, do you know this one? Do you know who it is? Well, is it not Track X? Is it the is it the one? no, no, it's not the Track X. it's it's kind of like yours. It's one of one of these free plugins that's out there.

**[`13:18.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=798.80)** And basically what it allows you to do is to do to do um uh luma mask. That's what it's called. It's called Luma mask. So essentially what you do is you have your background clip is say, you know, the gentle, you know, uh water of a pond.

**[`13:34.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=814.96)** Okay? And then I want to put um, you know, two two box, you know, box shots, you know, box left, box right of two people talking about water purity or something. Look at that. I'm just inventing a show as we go. So the easiest way to do that, um, well the easiest way is to just cut and crop, but the problem is that's not very flexible.

**[`13:56.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=836.08)** But with this um plug-in, you can you place the plug-in on a clip and then there's a an image well in the plugin. And if and if you haven't seen these, the image wells are the the little boxes that look they have a big arrow in it.

**[`14:09.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=849.68)** And the intention is that you can place an image or a clip in that and it will it will participate in the creation of the of the the final effect. And so the image well you can put a black and white alpha which is a shape that will cut a hole.

**[`14:25.920`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=865.92)** And the beauty of this thing is you don't have to do a bunch of nesting and stuff and subclips and compound clips whatever and it's just one thing and you drop it on a clip and then you drop a black and white alpha. So I was using this thing and it was and Kes was going on about it.

**[`14:39.520`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=879.52)** It's like, oh, it's a great little plugin. You gotta get it. It's one of my favorite. So I went and I found it and I was like, okay, this is really cool. But the very first time I wanted to use it, the content that I wanted to put in the alpha shape that I was making.

**[`14:53.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=893.44)** I think this is definitely going to end up being a tutorial. The content that I wanted to put in the alpha shape that I was making didn't line up. So I was like, oh, well, I just want to move the clip inside the alpha seems you know seems fine.

**[`15:09.760`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=909.76)** So I turn on the little um whatever the little um the lower left hand grab handle bar you know the the thing so I can change the the the transform, I guess it's called, of the clip, and the alpha moved with it. So I was like, oh, this is not what I wanted to do.

**[`15:26.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=926.64)** I need to be able to move the content that I am pouring into the track, uh, the travel what the luma mask and so I thought I'm gonna put on my best best Alex Gollner and I right-clicked on his I uh plug-in and this is a good tip.

**[`15:45.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=945.20)** so if you see a plugin that's close to what you want, you right-click on that thing and you um it says open in motion. So I actually went in there and I turned on the I turned on the the attribute or uh the I published the parameters of position.

**[`16:03.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=963.60)** And now all of a sudden I have another copy of this guy's plugin and I called it Luma Mask position and I have an X and a Y and I can position my clip inside the travel mask. And I was like, I can't wait to tell this to Alex.

**[`16:17.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=977.12)** I'm like a genius over here. That's exactly that's exactly how you start off, how how you get into make changes changes and how motion suddenly seems, instead of being that mysterious thing that has lots of things flying around inside that I don't seem to control to say, wait a minute, if I try and ignore all the other things in that house, if I just peek my head through the front door and I go into the hull and just, you know, put a parcel on the on the front table and then

**[`16:42.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1002.00)** leave. Not worry about all the ghosts inside there, the sc scary monsters which is the r the rest of motion and leave and go, I think I've done good work in there. Let's see. And then it works. And you think, okay, motions just got that little bit less scary.

**[`16:55.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1015.28)** Well it's funny. I mean, it it's very it's very similar to the way that I I fixed some HTML stuff on uh the Digital Cinema Cafe website and I was like I was just I was just tippy toe very carefully going in there to the CSS style sheets and changing stuff and I bare I just barely know what I'm doing, so I really had no business being in there, but I've I'm actually picturing a bit of Scooby-Doo in a w uh shaggy way squee sneaking in there before running out.

**[`17:24.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1044.88)** It's funny you mentioned Scooby-Doo because just uh I think just earlier today I was looking at your website and you were saying, here's a new Alex 4D flashback effect with the Scooby-Doo flash you're calling you're describing it as the Scooby-Doo. I think you've been watching a lot of old 70s cartoons, have you?

**[`17:42.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1062.64)** Yeah, absolutely. I mean I think it's also maybe uh Wayne's world in which they describe this describe going back a little bit and everyone on the screen goes

**[`17:52.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1072.16)** Yeah, yeah exactly exactly so um I think the last time we talked, I I said that you should really consider doing something where you like package your tutorials in a group or something, and I know you haven't done that, but today it dawned on me when I did this this one little fix on this uh Luma mask plug-in that that would be a wonderful tutorials uh series for you to do where you take a current effect and you show, you know, like this is I'm gonna break it down so like

**[`18:25.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1105.04)** basically my mom could do this. Here's how you go in and and I'm gonna do it for this Luma mask one, how I added the pos the position, I published the position controls because it it really does kind of crack the door open to like a whole nother level of of capabilities and frankly you're the guy who should be doing it because you're a genius at this stuff.

**[`18:51.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1131.20)** That is a good idea. It's a kind of um it's more about n trying to limit what you explain at one time as opposed to say, hey yeah, why I'm here, you can also do this, and you can do that, you can do it on-stream control, you can connect the on-screen controls together.

**[`19:04.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1144.48)** Exactly. And so that's the dangerous thing about these kind of tutorials is that you have to say, okay, I'll have to leave that to the next stage or I'll have to ask people to look at this other thing first and what the prerequisites are. So it's a matter of kind of, yeah, it's a trade-off.

**[`19:18.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1158.64)** Uh I mean the great thing is that there are also I could should point out to Ripple training, there are some good online I haven't used their Ripple training uh stuff, but I I've seen moments of it and just the the clues about how to make small changes and then big changes and big plugins for uh Final Cut Pro 10 using um motion.

**[`19:38.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1178.40)** It's really cool. But um they also remember in Motion they do have also a load of free tutorials every every almost every week there's a free Final Cut Pro 10 thing. So that's usually 10, 15, 20 minutes long from Ripple training. Right. Mark Spencer Mark Spencer, which is amazing and he's really good.

**[`19:56.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1196.64)** But they that's usually about final cut per 10. But maybe one in four weeks they suddenly do a motion thing as well. So, um, I I s tweet along whenever time there's an update, usually when they do when they add a new one of their videos to their YouTube list.

**[`20:08.560`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1208.56)** I've actually got a Final Cut Pro 10 and also motion list and they've got like six or seven hours worth of few tutorials for Final Cut Pro 10 like 10 minutes at a time and I need to update that. But there is stuff out there, but you're right.

**[`20:21.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1221.68)** There's essentially there's just one, there's two people uh doing motion tutorials and uh the other guy, um, Simon Ubsdal who is uh um yeah, he's one of those crazy motion guys who kind of I look at it and go, Ooh, yeah, it's nice to, you know, it's nice to have someone spurring me on and uh being better than me quite a lot and also, you know, so there's there's somebody either up here or down here, depending on how you look at motion.

**[`20:48.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1248.16)** Yeah. Well up there in the clouds or down there and the dubs try to kind of uh explain it all, but uh but he does some amazing things as well. Yeah, and I and I I really I really do think, you know, you hit the nail on the head that, you know, a lot of times you do have to just strip it down to the simplest thing and not and not feel like, you know, I need to show off of, you know, one one of the tutorials that I did on

**[`21:13.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1273.20)** my website, it was an after effects thing, and all I talk about is some of the tricks and ins and outs of RAM previewing, which is kind of a lost art. Like a lot of people don't really understand all the subtleties and nuances of of RAM previewing in After Effects.

**[`21:30.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1290.48)** And so I just said, you know, I'm just gonna explain that. And actually it's been a it's been a pretty pretty well accepted tutorial. You know, it gets it gets a few views. And um, and I think that I think that from a training standpoint, um, sometimes limiting is better.

**[`21:48.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1308.40)** You limit it to the to to a level of comprehension and then that goes on and inspires people to go further, you know? I mean, it's more to say I'm not I as I say, I'm only gonna make the front hall of this home kind of a place you wanna poke your head in in the front door and I'm not gonna tell you take you into the darkest pantry or into the secret library through the secret door because otherwise I'm gonna scare you.

**[`22:10.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1330.72)** So yeah other the thing about the funny thing about motion and plugins and stuff like that, the fact that to some ext to a great extent they weren't really updated in Final Cut Pro 10.1 shows is one of the things, sadly, again, we have to use our silly uh amusement say and I have to, you know, uh kill a rabbit and look into certain parts of it and then try and guess what Apple is thinking with Final Cut Pro, but we've got a new sign.

**[`22:36.560`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1356.56)** A new sign has come from the Apple gods. And what is the sign? And the sign is what they didn't update in Final Cut Pro ten point one.

**[`22:44.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1364.96)** What they didn't update was much the features of the effect system, though when the motion only had very few new features inside it. a few only The plugins only have a few one or two new controls and there's very few of them. So the question is, it shows that essentially Apple think, well, tick box from version ten point zero because they all they seem to work.

**[`23:12.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1392.00)** We have an ecosystem. People produce new plugins all the time. People pay for them, people make them for free and people are using them and they're being shared amongst people. So the ecosystem in terms of production and use, those kind of plugins for effects, that's obviously been a huge success.

**[`23:27.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1407.84)** So uh and the side of that is the fact they haven't made it that easy or that obvious to or that quick to make new kinds of plugins or new effects type plugins. So it shows that Apple are thinking, okay, for this version, let's not spend too much time making motion and i.e.

**[`23:44.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1424.88)** the the effects system in final cup protein do that much more. Let's concentrate on other stuff. So it's almost like they said, okay, we've got this real-time rendering system and effect system, the kind of stuff that motion is, and that that's why, you know, I turn background rendering off in Final Cut Pro ten.

**[`24:02.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1442.96)** Um, you know, why have it if all all I need to do is render maybe a few time lapse clips every once in a while and everything else I can keep up on on my old, you know, 2010 Mac or iMac. Um, so if that's so, um, what job has that done?

**[`24:17.520`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1457.52)** Well, that's appealed to the non-editor user, you know, the lawyer, the doctor, the uh firefighter who suddenly wants to make a video, or all the people who are very smart have got full-time jobs but also want to do video and stuff like that, which is The people that are infinitely st smarter than you and I.

**[`24:36.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1476.00)** Exactly, because they've actually got a proper job and also they do they dabble with this, but if you say final cup report. We're professional dabblers, aren't we? Exactly. They they're the dabblers who kind of need software that doesn't they don't they don't miss tracks because they never had them, but they just go, oh, okay, if I slide this thing over here and I connect this to that and I add this effect and um cool, well I've made my friend's wedding video or I'm a photographer and I know a little bit

**[`25:00.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1500.24)** about stuff but I don't you know, I I I know about Illustrator maybe and I know about Photoshop, but uh they have layers in there but not kind of all powerful lay layers, layers that do too much. They have a little bit of layering and that's you know.

**[`25:14.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1514.16)** So um in fact I uh so that was was Final Cut pro 10.0 onwards or 10.0 whatever 10.09 and now Final Cut pro 10.1 is like okay we've attracted those guys. Those gals are and those people are all gonna share and spread the good news of our Final Cut Pro 10 is great.

**[`25:33.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1533.84)** Now let's start appeal to those workflow guys. It's the workflow version. So I wanted to get there. So What do you think about the fact uh um how do you describe the workflow changes between 10.0 and 10.1? Well, I mean there's two. There's the um, hey, we got it wrong, we admitted it.

**[`25:55.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1555.84)** We thought we could because Aperture did quite well, you know. Uh, photographers, one-man bands, usually photographers work on themselves with their studio, maybe two or three Macs. Um, hey, editing's like photography, right? Yeah, okay. Uh, Final Cut Pro 10. Um, events, projects, cool, drives, backups, yeah, explore, copy.

**[`26:17.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1577.60)** Okay, yeah, we'll make it like Aperture because nobody got enough acts about Aperture and Aperture's like a big version of ice photo, so we never got in trouble with that. Cool. Oh, hey, these guys are really complaining about this. what's going on with the oh okay, now this looks really bad.

**[`26:34.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1594.00)** Oh no, there's really lots of examples of why this metaphor doesn't work. Yeah. And um oh yeah, but we want to make it so it's a bit like iOS, you know, in which the applications control access to the content and each app has controls access to the content because that works so well for iOS and we want to just have it in our back pocket so that if people are coming for iOS, they don't have to worry about Macs directories and folders and drives and stuff like that.

**[`26:58.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1618.64)** We'll just have each app look after the all the content. Ah. Okay. You really are doing a one man dialogue here of of probably of probably two years of conferences inside the Apple buildings. No, it is like, no, but we'll add this feature, we'll add version 10.03, we'll add a feature that will make it work well and 10.06 and yeah, yeah, let's stick with it.

**[`27:19.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1639.36)** It's like and then I bet, you know, beginning of 2013, it's like, oh, okay. This really hasn't worked. Now, uh, how do you how does do this editing software work? Now they I m I heard this Final Cut Pro seven app created by I don't know who the guy which guys created it.

**[`27:34.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1654.96)** Okay, what does that have? Things are long gone. Exactly, but I I think we've got an old m, you know, an old Mac uh uh you know Performer 7600-100 that we can load it up on and then we can check it out. Hey, they've got this thing, it's called a project and uh you seem to have bins in it and you seem to have hey you can have and they're all connected together in one handy little app a little file.

**[`27:58.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1678.40)** Yeah, I mean I don't know the other LEs might have it. I don't know about that, but um okay. Now we can't call it a project, so um okay, we'll call it a lot of I already spoiled that word someplace else. so instead of calling that a sequence or a timeline or a thing that um editors have heard of, or even in fact most people who have a concept of a project needing more than one timeline.

**[`28:18.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1698.24)** So there are people listening right now who are like, you know, I really wanted to learn about Final Cut. Probably I didn't know this was a d a a one man performance art piece in s yeah, called A Year Inside Apple Corporate. Well, I mean, this is what it seems like to me.

**[`28:34.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1714.72)** I mean the it's No, I you know, I to go back to the first thing that you said, I think it was I think you were spot on because ultimately to change changed the metaphor, which was two folders, one for events and one for projects. And even though there are things in each folder that are dependent on each other because they belong to a particular job, Apple really had to back away from that and say, yeah, we got it wrong.

**[`29:06.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1746.96)** Yeah. You know, I mean there's really I I I don't know any other way to interpret the fact that they said, yeah, we're gonna make a new thing called a library, and it's gonna be a little bit like the old project files and a little bit like the old scratch disk folder.

**[`29:24.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1764.64)** I mean, but what's really cool about it is that it's it's actually a bit avid-y in a funny sort of way because it's like, hey, if I open the package contents inside the uh sparse, you know, the sparse project.fcp file, you know, as you rec call it, the Windows logo that's gone all, you know, had too much grape juice or something like that, it's like, you know, I I well it's no t have so much grape juice you could tell completely purple but um so if you look inside that it's

**[`29:52.320`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1792.32)** like oh okay like before and also like Avid you end up with um directories or sorry folders with files in it and each file represents a certain, you know, a thing that's in the UI. that's actually really good. So you have for people who want to mess around inside, you've got the same file of the same folder structure that you had in previous uh events and projects, but they're all combined it together and it show themselves as a single file.

**[`30:16.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1816.88)** So it's like we used to work with sparse disks, but don't it work anymore. They've took the sparse disk idea and said, okay, that's what it will officially be. We could say you can combine all together logically into a a wider thing made up of events and projects and make a single to most people it will be a single file you can back up and copy and all that kind of stuff.

**[`30:36.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1836.40)** And for some people you could up up up up inside. But the cool thing about it is it's those files are really quite the structure is quite tough. I could actually, say for example, I've got a load of um clips and and they're in an event.

**[`30:51.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1851.36)** Uh say for example um loads of content and I want to add time code to it I can drag those clips and put them into compressor or use another app and I can add loads of time code to them. and as long as I keep the originals and put them into a different folder and make sure that the new clips with the same timecode names have the same name, the file size can be different, they can be a different size, they can be a can be a different almost a different

**[`31:18.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1878.88)** codec. And Final Card Pro 10.1 will just go, Well, I'm looking for that clip with that name. I'm I'm gonna trust the person who's been messing around in here and knows what they're doing and I'm just gonna show it now with time code. So that's a really interesting thing that although all this content inside the Final Cult Pro library is really hidden, but if you know what you're doing, it's quite clever that this is a thing that can now be used by a a someone Somebody solving a problem, a workflow

**[`31:46.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1906.72)** problem, can actually get inside, mess all of those files using another app, and then as long as you put them back, you put that thing back where it came from, to quote uh Monsters Inc., as long as you put something back where it came from and it looks similar enough, Final Cut Pro will go, okay, it's up to you.

**[`32:02.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1922.40)** You've done something quite dangerous, but I'm going to quite try and show it and that's absolutely quite cool. And also it means that the developers, the other side of developers, which have been supported better in 10.1, have got better control, which is the people doing stuff with XML and import and export and that kind of control and more stuff with metadata, which has improved in final cut pro 10.1, but we're not going to see the results of that for a while because it's up to um third party developers to, you

**[`32:27.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1947.60)** know, mess around, learn how to do the interesting things with it. So yeah, that's the kind of thing that the under the hood 10.1 uh you know it's one of those Apple updates where you say, Yeah, it's good, it's new, they've answered these things, it's like butter.

**[`32:42.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1962.96)** But 10.1? Surely this is 10.0.10, really, or 10.0.13 to a game. Well, no, I mean I don't know about I don't know about that. I mean they they fundamentally changed the structure of your file folders, of your file system. They did, but that's a major change.

**[`33:00.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1980.80)** It may not it may not seem like in my timeline. It's certainly not in my timeline, things aren't different. There's a few new things in my in my event library, you know, because now I have a section for proper projects that aren't, you know, down below in the crazy town.

**[`33:17.920`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=1997.92)** But, you know, I mean I like that. I like the way that gets organized. I I I I think it's fair to call it a 10.1. I I do really, but what I'm saying is that it's one of those things where you want with an update sometimes you want lots of things to change.

**[`33:32.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2012.96)** On the other hand, you don't want too many things to change. And it's one of those things where you realize over a while, oh, this is a bigger update than I thought it was. It's a bit like, you know, in March you'd be just playing with something and say, you're doing some through edits or you're messing around with fit to fill with re-time and you're just saying Oh yeah, I couldn't do that before, could I?

**[`33:50.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2030.96)** Yeah, so you find yourself the last three hours you've been using the features that you couldn't have used before and you think, oh and also you've been doing quite complicated things with libraries and sharing libraries with other people and stuff like that and you realise, oh, they've thought about lots of stuff that I've never thought about, but actually they've they thought about it a few months ago and I've now actually come up with their edge condition and you realize that it's a deeper update than you realize.

**[`34:11.760`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2051.76)** It's one of those. And I that's perfectly cool. And I think it is a big update, you know. I was trying to explain to somebody um over the phone a few weeks ago. Um, I said, well, I th he he goes he goes, what what are the big changes?

**[`34:24.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2064.72)** And I said, well, some of the changes are not going to seem like big changes to you because you've never used 10.0. But I will tell you, you know, like one of the huge ones is the thing of the ability to strip your audio away from synchronized clips or multicam clips.

**[`34:42.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2082.00)** No, but but but see, I tell you that and you're thinking in your head, Well, why wouldn't I be able to do that? To which case I say, you have no idea the level of frustration that I went through when I couldn't do that before. But it's awesome that it's there now, but it doesn't seem like it's something that you want to make a big bullet point about and, you know, strout from a mountaintop.

**[`35:02.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2102.64)** Look what I'm doing. I'm stripping audio away like I should have been able to do two years ago. It's a bit like saying, and now I don't meet my husband anymore. That's great. It's like saying that. You know, you don't really want to point out the fact that you weren't necessarily doing the right thing before.

**[`35:16.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2116.48)** But I I do think it's a big update. It's just that it w it's one of those subtle ones. It's a bit like when a new Mac comes out and you say, I want it to be so much better, but I don't want it to be doo different.

**[`35:26.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2126.00)** And you wanna it's more like you wanna be bored but you wanna be excited at the same time by it. But so so I think it's really cool. And so what I'm getting out of it is what does it say about the future of of of Final Cut Pro and Apple and, you know, and to some extent, why it was needed so much to the market, the Mac Pro?

**[`35:44.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2144.96)** Because it's like, it's a big deal, you know, explains the Mac Pro and shows what Multiprocessing works. The new version of Apple's attitude towards multi-processing was to say use graphic cards to do lots of calculations that don't necessarily go on the screen. So that's one interesting aspect of it.

**[`36:00.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2160.24)** So it's a demo app for people, for developers to say, you know, even the new reviews on a Mac Pro is saying it's a really good machine, but you need to have new versions of software to to really appreciate the extra speed because it's almost like the um uh the benchmarks that we do, the things that are testing the software, um, it's like, hey, this new Mac Pro is pretty fast and look, it's 15% faster, 20% faster, and people are sort of thinking, well, I'm actually if I actually am on

**[`36:25.760`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2185.76)** this new Mac Pro, it's so much faster. It's almost like the testing software isn't very good. So Apple is like, okay, we've had these problems in the we you know, the Mac Pro has been developed for a long time. Let's really tie in Final Cut Pro 10 to the Mac Pro.

**[`36:39.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2199.20)** So when somebody says, yeah, it looks very cool and it's quite fast. It's almost like the benchmarks aren't a good enough demo of the new machine, so it's almost like they kind of held back Final Cut Pro 10. Oh, I'm sure they didn't I'm sure they released it as soon as they could, but it's almost as if they shared held it back to say, right, every time this thing is reviewed, we want somebody to say, even though you need new software to make the most of it, when you do have

**[`37:04.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2224.40)** it, then you get something like Final Card Pro 10, you know, or secretly inside Motion, Motion is so much faster, and of course the copy of motion that's inside Final Cut Pro 10 is it makes it go so fast for all the rendering and everything like that.

**[`37:16.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2236.08)** It's almost to say to developers, please um see the difference here uh and try and use the features that we've used to make this app faster in your apps and then eventually, you know, to make up with the fact that Adobe won't. So it's interesting, you just said something that I didn't realize.

**[`37:32.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2252.80)** So you what you're saying is there is a copy of motion that's sort of embedded in Final Cut to make all of the effects work, is that correct? It's exactly what it is. Yeah, so that's how it works in terms of um all the compositing, all the um Ken Burns effect, all that kind of stuff.

**[`37:48.560`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2268.56)** I mean, again, this is um all the evidence points to this. I'm not enough of a programmer to be able to decompile the final cut pro 10, but given the fact there's a whole copy of motion in there, including the UI for doing things that we don't get the access for doing, um, all the compositing aspect of it, all the stack, um, it it is a copy of motion.

**[`38:09.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2289.04)** So that's why when you look at the new version of motion that came out at the same time, version 5.1, there's no particular new features apart from some bug fix and stuff like that and and a few little changes to some of the effects. The fact that it's discompositing and rendering so much faster There's an that same copy is hidden inside Final Cut Pro 10 and that's how it works.

**[`38:29.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2309.60)** And that's why it's a that's why a motion effect is just a few K, it's just, you know, a couple hundred K and it's just a bit of a text file. Yeah, when I'm When I when I made my copy of the Luma mask thing, I realized it was like 700K.

**[`38:44.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2324.00)** It was nothing. Exactly. So that's a bit of XML. That's a bit of instructions to say to an app, uh, you know, it's to say to motion, okay, put this graph to put this layer here, put this layer here, feed this thing into this and display it at this size.

**[`38:56.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2336.40)** Okay, so that's what that XML file says. Well, if mo if I if this is supposed to be used by Final Cut Pro to 10 to do something, then how how how can it do you know, how does it with a small amount of text, how is it going to do that?

**[`39:10.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2350.08)** Well, if there's a whole copy of motion inside Final Cut Pro, it goes, okay, hey, motion that's inside you, inside myself. God, I'm getting all telling lots of stories, I've got a little slight kind of multiple personality disorder today. Now I have a copy of Final Cut Pro 10 that's talking to itself.

**[`39:24.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2364.24)** Anyway. So Final Cut Pro says to itself, okay, I'll pass this off to my um deformed twin. No, maybe that's going a bit too far. Uh so uh uh but yeah, I'll f I'll pass this on to um the motion that's inside me and say, okay, I'll hand this off to you.

**[`39:39.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2379.20)** You do the r a rendering and stuff like that and I'll give you a win window to put it into and also a file to update. And the motion just interprets its thinking as if somebody's using a copy of motion. So that's how it works. I I hadn't noticed that the new versions were were uh noticeably faster.

**[`39:57.760`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2397.76)** But again, I I don't I'm not doing anywhere near as much as you are. You're saying that the the latest motion and motion inside of Final Cut are a lot faster, huh? Absolutely. I mean, I think is that um it's more that if, you know, they they work fast even and I've got, as I said, I've got an iMac, I think it's from 2011.

**[`40:17.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2417.20)** It certainly isn't from 2013. And um it's it's more that i just generally it's got better drivers to for working for the grap the GPU in my in the quite there's a reasonable amount of graphics in my GPU, so it's doing that quite well. And I think it's not almost as if they're saying, um, if m whatever we do to motion to make it faster, uh, it's gonna make Final Cut Pro 10 faster, and that's good news.

**[`40:43.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2443.44)** And we because the way people the clever thing I think about what motion is, this is a pure guess, is that people say, well, you know, I had one effect to something, then I had two and three and four. And the weird thing is it doesn't, I had four times the effects to the same clip, but it doesn't go four times slower.

**[`41:02.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2462.72)** So even if it's the same thing like blur and I add another blur to it, another blur, and for some reason, um, it's still it does it for some reason it still um doesn't go that much slower. It's a bit like say say it takes two seconds to make it blurry and I had three copies.

**[`41:17.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2477.36)** It doesn't make it six seconds. It's only a little bit slower. It's because the effects inside Motion and the effects of inside Final Cut Pro Pro are, I would say they're designed so that they if you add those things together inside a GPU somewhere, you know, whatever kind of GPU is, whether it's from Nvidia or the other or for AMD, what it does is combines them all together in a single program.

**[`41:42.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2502.80)** Instead of saying, okay, on this frame use effect one, effect two, effect three, what it's really doing is saying, well, if I combine effect one, two, and three in a new new intermediate special effect, an effect that combines them together, then I'm not doing uh there's not there's no redundant stuff inside that effect.

**[`42:03.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2523.28)** I'm combining them all together temporarily and then applying applying that combined effect to the to the video clip. What you're saying is that there that it's uh and actually this is kind of a a recurring theme. I talk all the time about working smarter and not harder.

**[`42:21.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2541.04)** And that's essentially what they're doing with the rendering engine. So I think what they do is they say there's three effects you have applied to a clip. Every single time those three effects are combined into one clip for as a special case. Sorry, applied those three effects are combined into one effect and then applied to the same clip.

**[`42:38.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2558.48)** So it's a bit like, so I may say, why can't motion do this, that, the other? Why can't it do this? Why can't you combine and these why can't I have these extra effects in motion that can do this, that, the other, like a maybe much more advanced 3D or sort of things like that?

**[`42:52.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2572.16)** It's a bit like saying, okay, what can be done inside the GPU with not too many commands? Right. Those are the effects we'll add, as opposed to so we know that when they combine together with other effects and other features, we know that'll render back and play back very fast in the GPU.

**[`43:08.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2588.48)** So motion is a bit like motion is a app for creating programs that run inside GPUs. So it has to work with what GPUs can do. Interesting. Yeah. And then that program Motion, which, you know, was created by a third party, I think, and then was included, Motion 3 was included in the FileCut Studio a long time ago, um, it was almost like if somebody said, Oh, I've got this great uh developer tool that is used for creating GPU programs, but I put it in with a user interface which says,

**[`43:43.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2623.12)** hey, don't worry about um keyframes, but we'll give you keyframes if you really want, and all these other features, and we'll make it accessible to motion graphics designers. And I sorry to say it, but I it was a bit it's effectively in the long run been a flop.

**[`43:58.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2638.16)** It didn't generally work. It wasn't in design to um after effects uh Quark Express. So Quark Express, desktop publishing program, comes out in 1987, does really well. And then uh Adobe come along with InDesign. And InDesign eventually slowly crushes over a period of 10 or 12 years the previous desktop publishing king.

**[`44:17.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2657.68)** and maybe Apple kind of thought, hey, we've got these people over here, this guy who created Motion and it was really good. And uh After Effects, it doesn't isn't a GPU app. It's not inside the GPU. That's why they've got their rendering problem. It's all designed on what graph animators want to do.

**[`44:33.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2673.36)** It's not it's that's why they have their ramp preview thing and that's why you need to know about ramp previewing because it can't do things in real time necessarily, although now of course there's so much power inside new computers that it's so good. After effects new computers have now made After Effects much more usable, much more play aroundable in whereas in motion ten years ago you're just going, yeah, I'll just try it out.

**[`44:55.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2695.20)** I'll keep it looping. Add new effects. Really cool. So um I think when you show that to an a typical after effects uh animator, they're like, What? How is that even possible? But so that's the sad thing is from the point of view of motion is it it never really worked, it never really beat, it never became a kind of um a serious contender uh up against after effects.

**[`45:18.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2718.08)** I think keyframing was just too a thing that everyone says, okay, what After Effects is, is illustrator plus time, and you can see all these values, like this coordinate or this um blurriness or whatever it is, I could set a keyframe here and set it over there.

**[`45:37.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2737.12)** It's like avid combined with Illustrator. And people were so happy with that. The idea of using motion the way it really should be used, which is to use behaviors, which is to say, okay, we're gonna have a thing that generally fades something in, fades something out, or adds particles over time and using these various parameters.

**[`45:56.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2756.40)** Conceptually it was just too far for motion graphics people to think it's worth a bother, to say, well can't I just, isn't it quicker just to do the keyframes I wanted to do? He says, well, no, if you want to start fiddling with this thing, if you want to start changing the parameters, how things change over time, in the long run, it's better just to move a slider, but we're going to create a behavior, a thing that happens over time that's more advanced than you setting 15 different keyframes that are

**[`46:20.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2780.16)** like, you know, keyframe zero and keyframe frame 25. What I used to find myself in an Artifacts doing is going, okay, I set all these initial conditions in keyframe zero for this effect, this filter, that position, all that kind of stuff on these 15 different layers, and then I do it again at keyframe 25.

**[`46:37.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2797.68)** And then I look at it and go, okay, well, I think maybe I'll make it so that happens at keyframe 63. You know, you could do that, you can drag all the keyframes horizontally. But what you really should do is just have a single set of controls or a single UI to say this is conceptually the changes were amongst all these different layers this is this behavior and just bundle them all together and say conceptually from a visual language point of view I can combine them all together right because what

**[`47:04.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2824.80)** you should do at a certain point once you've set everything up, which is what you can do now without expressions, obviously in um After Effects, you can say, with a bit of work, link everything together and say, okay, if I link that layer to the blurriness of this layer and this layer too.

**[`47:18.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2838.40)** the other parameter, then by changing this one value of blurriness on this on this word, I'm really controlling all the different layers at once. If you are a bit more advanced with expressions, then but it's a kind of kind of hack on a hack. It's like taking one thing and combining all together.

**[`47:36.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2856.88)** And I think that that's the thing. Motion graphics designers go, God, that motion thing is just so mysterious. I just can't predict what the hell it's gonna do. And I think I I think of myself as a good motion graphics designer when the catch is the cat I feel bad about trying to use it because I can't predict what's going to happen.

**[`47:52.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2872.40)** So I think I'll go to after effects so I can predict what then that's going to do. But then the question is about effects, about expressions, the scripting part of after effects, the bit that says, okay, take the math that links this to that and change the angle of this and, you know, keep everything in sync and do lots of calculations and look at values a few keep a few seconds in the future and calculate stuff.

**[`48:12.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2892.80)** I mean, how many people who use After Effects really do that? I mean I think that I did when I had to solve a problem and that's how you learn because there's a specific problem goes. Right. That problem needs of expressions. I guess I'm gonna have to learn them because I need to solve this problem but I got three hours to do it.

**[`48:28.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2908.80)** Damn, here goes. Expressions about I'm coming after you. I think that's how I think that's one expression that I use on a recurring basis, and it's one that I found online for after effects and it's a and it's sort of an organic bounce effect, you know, like boom, boom, boom, boom, you know, like like like word slides in, it goes you know, sort of bounces in.

**[`48:51.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2931.68)** And it's a it's a hunk of text. And I even, you know, I just have it on a text file basically on my desktop, not exactly, but sort of, and I just like, oh, I'm gonna bounce in some text and I just copy and paste that expression in.

**[`49:03.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2943.36)** I have no idea what it's doing. I have no idea how it works. I have no idea the kind of what I call a big bucket mind that actually wrote that. I don't know how that person, you know, came about doing that, but I like this hunk of text and I know when I paste it in it'll do some bouncing.

**[`49:22.320`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2962.32)** Yeah, so uh the motion motion is like that. It it's like expressions only, but it's doing it with behaviors. and That's such a mysterious box to folk and they just say, why why come up with an alternate motion graphics app when we've got After Effects? It comes free with with Photoshop is the way that it's seen.

**[`49:42.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2982.16)** I actually see it. It's a free app that comes with Photoshop. It isn't a separate thing. But Apple saves the day and say, okay, um, there isn't a motion culture as much as we'd like. There isn't people sharing it. There isn't it isn't a v even a proper battle.

**[`49:56.320`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=2996.32)** There isn't a kind of the aftereffects of motion wars that we're to kind of expect if the kind of battle if it really was even close to being it isn't even, you know, Mac versus PC back in the in the uh late 90s, you know, 15 years ago.

**[`50:09.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3009.36)** It's like, what motion? Oh yeah, that thing. That's just that's just a bit kind of too eerie and weird. tried. I really tried to use it. I really did. And I I ha I always had the greatest respect for guys like like Mark Spencer and some of the demos that I've seen coming out of Apple in the day, but I was like, I just you know, I've said this many times.

**[`50:28.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3028.08)** I have a lot of keyframes invested in After Effects. I've been using it since before it was a a a Windows-based application. And it's really hard to change the way my mind thinks. But it's interesting that the the price of motion and the price of compressor gives us a real clue of Apple saying, Well, you know, we've got lots of information about how people use Final Cut Studio.

**[`50:53.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3053.44)** You know, Final Cut Studio, there's three versions of it. You know, there's Final Cut 5, 6, and 7, and this associated apps of compressor and motion. And those those three versions of File Card Studio. And just by looking at the bug fixes, the feedback from the various apps around the world, how many people, the price of the app, as well as its features, determine how much they think people are using it.

**[`51:15.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3075.04)** You know, in the case of motion, the price is so little as to be kind of ridiculous given how powerful it is. I mean what I what I say to now people is it's 75% of the features of After Effects for a tenth of the price.

**[`51:29.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3089.04)** And of course, when it was retail you could tell that, but now you can't really tell it anymore because everything is kind of all fuzzy when it comes to price. But from a power or even put conceptual point of view, it doesn't do everything that Artfrex do, but it does so much of it for so little, well, for so little money, but also funnily enough for so much little CPU and GPU time inside your computer is actually not even using too much of your computer to do all this.

**[`51:53.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3113.20)** If you could add if you could add one feature to to a motion, what would it be?

**[`52:02.560`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3122.56)** Funnily enough, it is to do with plugin making. So I I I've been thinking about this a little bit recently. Um, what would it be? It's

**[`52:14.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3134.72)** we weirdly enough, it would lead to doing some very interesting things with adjustment layers or to do something will be really amazing for Final Capro editors. Now what was it?

**[`52:27.520`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3147.52)** I want to be able to I want to be able to get access to more Final Cut Pro 10 layers inside um After Effects. Now I oh yeah, I think You mean motion Yeah, I mean motion, yes. So yeah, inside motion I'd like to make it so that I can't what w what it was.

**[`52:48.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3168.24)** It's related to that. I'm gonna I'm gonna write about motion to some extent for the 25 people in the world who are interested. I'm just gonna do just like a it's like a it's like a personal Christmas letter to Mark Spencer. Exactly. So essentially there's a Mark and you know so there's Richard Taylor who does his, you know, top 100, top 200, top 300 list of uh work Final Cut Pro 10 features that he'd like to see the uh Richard Mr.

**[`53:13.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3193.28)** Scrolling timeline tailor. Uh and I kind of uh I kinda wanna do the same for You know, I I had to do something. A c one of my clients had done he had recorded um this rap thing that he wanted to use in his video and he recorded it himself in his home studio and he's like, yeah, now make it better.

**[`53:35.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3215.84)** And I had to open up Garage Band. And I don't normally use Garage Band, but the first time it started to auto scroll, it was like, that's what Richard Taylor wants. Yeah. I mean, I know I I know about auto scroll, but yeah, the the he's kind of been thumping his chest about that one, hasn't he?

**[`53:52.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3232.24)** Yeah, I mean I I it's again one of those things where I I've he'll be nice to have, but it doesn't it doesn't it's not a thing that's uh a thing that's every time it's not like a a a bit of sand in my shoe every time I use the app to think I'd like to have that scrolling timeline.

**[`54:07.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3247.44)** It's a thing where I just go, I could see how people would like that. I'd like to ha sometimes have it, but I'd like to turn it off. But the fact that it doesn't have it isn't a kind of deal well, it's not a deal breaker for him either.

**[`54:17.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3257.44)** But um, yeah. No, I the I will uh essentially I will do a a list of um uh the the fifty things I want in motion, a hundred things I want in motion, and the fifteen people in the world who know or care about that will go, yeah, you know, m maybe nod their head and maybe come up with a few other ideas and stuff like that.

**[`54:38.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3278.16)** But um no, I think the funny thing about motion is the fact that I think if you add a one or two of these kind of things, the ones that are are quite handy for plug-in makers like me, then you would see very quickly lots of uh new fantastic I mean a thing I thought about recently I'd like a plug-in an effect to make an effect that if I apply it to a Final Cut Pro 10 it knows what role the clip is so say for example, I got a lower

**[`55:08.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3308.64)** third, so there's some text in it, I could if I could make it so that if you change the role of that clip in Final Cut Pro 10, then my plugin would do something different. That would be really useful. So I could display the English text or the French text or the German text if you just say, okay, change the role of um this clip to being the German lower third or the French lower third or maybe change the flag or something like that so I can make it so that

**[`55:34.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3334.16)** you could change loads of effects very quickly by just selecting them and changing their role. Something like that. I mean, so for example, there is a very small thing to just having a bit more access to what an editor is doing inside Motion would mean that plugin makers could do a whole lot more with plugins that would be really useful for editors.

**[`55:56.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3356.00)** So that kind of thing in which um I will be able to get access to the settings of other plugins and then make them the same or do styles. So just a couple of small changes that wouldn't affect the way I describe motion, which is essentially a thing for creating programs that go inside a GPU, but it would be really useful for creat creating plugins because now motion, although I use it for motion graphics and lots of people do, it didn't really go up against after effects in any useful way.

**[`56:23.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3383.84)** So hey, let's make it for using making plugins. Do you know here's the effect, the thing I I want for motion. The amazing thing you a motion idea. I want motion to be an amazing plugin that's available for Avid and After Effects and for Premiere. I want it to be a plugin that is actually a whole copy of the app, that only works as a plugin and then any NLE can use it.

**[`56:49.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3409.84)** And then that's interesting. Then effectively those little XML files that create plugins for Filecard Pro ten, let's make them available in Filecard Pro seven. I mean, of course, that's completely crazy. Or uh to to do that because the funny thing is that Apple if Apple just have a bigger community of stuff than say the great thing about that having motion a motion plugin that makes premiere play motion projects, but of course it would only work on the Mac, it wouldn't work on the PC.

**[`57:17.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3437.44)** So it would still do what motion is supposed to do, what Final Cut Pro is supposed to do, which is mainly sell Macs. So it was a bit like, hey, I'm using Adobe Premiere CC. Hey, but I want to use one of those Annex 4D plugins or those Ripple training plugins.

**[`57:32.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3452.16)** Hey, I can use them because there's going to be inside the this special plugin, which will be a bit like compressor, it'll be a separate app somewhere on the computer um every time inside after after effects or even in you know because you even after effects of actually if motion plugins and after effects you could do some really weird and crazy things that way uh linking its expressions together.

**[`57:51.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3471.60)** I don't think we're gonna see that. Um, but I tell you the two things that I would love to see, I would love to see um

**[`57:59.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3479.28)** better motion blur in inside of motion. There is a motion blur-esque type of thing, but it's not great. And actually, you know what, come to think of it, I haven't looked at it in 10.1, but I think I asked Mark Spencer. He's like, yeah, no, it's not it's no better.

**[`58:18.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3498.00)** Uh and the other thing I'd like to see, and I've heard a lot of people say this, why do you think we are not allowed to round trip from a Final Cut 10 timeline? Yeah, I it is interesting. I I explain explain round tripping if people don't know.

**[`58:37.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3517.36)** here's Here's what people would like. We have some graphics, some co a complicated animation that's been created in motion. But we're the editor. We're in uh Final Cut Pro 10. And there it is, it's a title sequence. And then somebody wants to make a couple of changes.

**[`58:53.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3533.12)** So what you do is you're in Final Cut Pro 10 timeline and you hold down the control down the control key or shortcut key and say edit in motion and then motion opens up, make changes on the motion timeline, do whatever you need to do to fix it, to change it, to re-time it, and you do save, and then when you switch back inside uh final uh inside motion, you switch back to Final Cut Pro 10, the changes happen and it renders it on top of your timeline.

**[`59:18.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3558.24)** That's what people want. Right. And it's and in in in the Adobe world this is called dynamic linking. You can dynamic link a clip out of your premiere timeline into After Effects. You can go to town on that clip. You can do whatever you want that you can do in After Effects on top of it.

**[`59:34.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3574.88)** And then you can open up your, you tab back into your premiere timeline and you're back and where there was a clip is now magically a a uh an after effects timeline basically and it all the All the stuff that you've done to it is there sitting in your premiere timeline.

**[`59:52.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3592.72)** Can you can you do it the other way? Can you be in After Effects and then have a layer which is a premiere timeline and open that up and then m do redo the edit? You are not the first person to say that. I've I've thought for a long time that Premiere would be great if it had a timeline a specialty layer called a timeline and you could bring in ten clips in a row and then you wouldn't end up with that what I call the stairway to heaven where it's

**[`1:00:19.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3619.60)** like, you know, clip one and then a clip then you go up a layer and clip two is butted up against it and clip three is butted up against that. Um yeah, I think it would be it would be an interesting functionality if they had like a timeline layer option.

**[`1:00:34.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3634.96)** But that I think I think Adobe's argument would be, yes, we do have that. It's called Premiere. which is I mean the thing is I would say that's just a uh somebody made a decision back in 2003 when they were doing this and they just it wasn't possible, so now you've got to come up with a marketing reason to say that it was never thought that everyone would ever need that.

**[`1:00:54.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3654.88)** Whereas of course if you're doing a title sequence to a movie or TV show and you've got, say, a video clip flying by and it's it there's edits inside that clip as it's flying through the screen, you want to be able to get to that timeline and make some changes sometimes in order so the edit you can move the roll the edit point so it lines up with something else happening at the same time, like some sparks coming out of the video clip, but you just can't do it that way

**[`1:01:15.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3675.04)** around. But anyway, to go back to why round tripping, it's almost like the Apple are thinking, how are we going to do proper versioning for this? Um it's i it is a mysterious thing because what you want, I mean what I I do I use motional the way you that you use After Effects kind of uh poor man's uh l linking and embedding.

**[`1:01:36.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3696.08)** So I work in motion uh and export a movie and put that movie into the timeline into uh final cut pro 10 as a animated sequence. Then I need to make changes. I just save that thing right on top. I go back into motion, make a change, keep the old version Yep.

**[`1:01:56.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3716.72)** of the rendered QuickTime movie, and then I just save a new one right on top of that old version. And Firelock Pro 10 doesn't know any better. It just goes, hey, this is a QuickTime clip. I don't particularly care what it is, I'll just play it back.

**[`1:02:07.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3727.68)** And you just, you know. So they I do that. I do what you do, but I do it with emotion, you know. And that works fine, but the but the real nirvana, the real holy grail is I have a five minute video clip of which I have used ten seconds, and now I want to send that 10 seconds with this in point and outpoint out to motion to do, you know, maybe it's a composite, maybe it is just a glow effect that, you know, is only available in motion.

**[`1:02:40.640`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3760.64)** And, you know, maybe the trick is uh that more people learn how to make, you know, some of these uh what I would call like an Alex 4D type plug-in. You know, because your plugins, getting back, getting back to where we started this conversation, your plugins are very hyper focused.

**[`1:02:56.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3776.88)** I'm not trying to do everything be everything to every person. Here is a little thing and basically it just grows and shrinks. You know, and and in essence what you're doing is you are making these little plugins that are like uh motion behaviors because you're making them with motion behaviors, aren't you?

**[`1:03:14.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3794.88)** Absolutely, yeah. So that's I kind of think it's almost like I'm c it I could create a whole series of plugins which were just like the advantage of emotional behavior so people would start to internalize that what what what's good about behaviors, just to say, um, you may not like this and it may seem a bit kind of dopey to use the behaviour, but in the long run, if you think it through and get used to them.

**[`1:03:36.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3816.96)** Oh no, I get you. I get you. Yeah, and and I mean is a marketing job really Oh no, no, no, absolutely. which is a good thing I'm saying Yeah, this goes back to working smarter and not harder. You know, sometimes it is easier to just it it it will take you less time to get this one effect done once if you just put your head down and keep clicking.

**[`1:04:00.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3840.48)** But if you take the if you take the detour and say, no, I'm gonna spend an hour and a half figuring out the smart way to do this. You will amortize that hour and a half worth of time over the course of, you know, the rest of your career, possibly, because now every time and this is sort of your philosophy of making plugins, you start doing something and you're like, hmm, I could invent a plugin for this.

**[`1:04:30.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3870.48)** And you leave you leave your edit for, you know, you've you've told me it some of them take you just mere minutes to do, but you would completely leave your edit, you are not making any forward progress on that while you take a sidetrack to I'm gonna go invent my own Alex4D plugin.

**[`1:04:46.480`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3886.48)** And whereas you might be at a negative in time investment at that moment, you've made it simpler to do the second, the third, the fourth, and the hundredth time. And that's that's working smarter and not harder. Yeah, I mean I I do that with the client lower thirds, obviously.

**[`1:05:06.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3906.16)** I mean, that's the thing that makes a lot of sense to me to say, oh, okay, well, um, I've got one video and I've got three lower thirds. Of course I could just do that quite quickly, but in the long run I think maybe another couple of videos to make and I know I'm going to be well on this video and I they come back for more.

**[`1:05:21.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3921.04)** Exactly. So I'll I'll cre in my in my clients folder there'll be a lower third that follows their branding guidelines, but I'll actually mess with the lower third thinking there's a good chance they'll actually want to add more text in this lower third, or this lower third may eventually be used as an intertitle as well.

**[`1:05:35.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3935.44)** So I'm going to add a few extra effect uh kind of controls to this lower third that even the client doesn't doesn't fit their branding guidelines, but I know that in a few hours time, when somebody says, Hey, you know, could you make it look make this text look a bit like it's lower third, but so it's half the bottom of half the screen or the top half of the screen, then I've already added those controls inside my lower third plugin, a temporary one, and I've just gone, yeah, okay, well,

**[`1:05:58.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3958.88)** I've already added that effect basically. would uh Help me out here, you would basically rig or publish a anchor point

**[`1:06:07.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3967.84)** command so that you could change the anchor point and push it up to the top of the screen. Yeah, and and and connect that anchor point also with maybe a cr to change the crop. So if I want to change the position of the edge of some graphic that's built inside the lower third, I could make change the height of it if they've got too much text or too little.

**[`1:06:24.080`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=3984.08)** Or even which is the more tricky thing is to actually which I is hard to do is to, you know, as you type for the background to change size to match the size of the of the stuff that you're doing, which is possible to do, but but it's very, you know, so when you're editing where you don't want to have to change the height of the graphic behind it, but you want it to be larger to match how much text you've got or smaller.

**[`1:06:43.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4003.28)** But uh yeah, you're right in terms of I mean, the funny thing is that round tripping used to work and people think of it in terms of, hey, this is a single clip that I want to process. The way I want round tripping to really work, if you're going to do it properly, is a bit like round tripping if, if you know, if I'm just going to put my faith, put my hands in in Apple and say, well, maybe it's like multicam.

**[`1:07:07.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4027.20)** Maybe they're only going to do it properly when it's really, really, really ready and totally bulletproof. There is definitely that possibility because everybody complained that multicam wasn't there until it was and now everybody's, you know, I I have had multiple conversations just in the last two weeks of people who have, you know, essentially they they don't necessarily say this out loud, but essentially what they're saying is the multicam was the thing that made them go, hmm, I need to take a look at this Final Cut 10.

**[`1:07:38.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4058.16)** Yeah, it's almost like they're saying multicloud it was a demo of the fact that uh Final Cut Pro 10 is a new platform. It's a new bit of software, it's a new code base, which means you can do things like have multiple frame rates, multiple clips in the same angle, and have them all flowing along and saying, hey, everyone who's using a i a phone filming, let's sync it all together with the in so it becomes conceptually what multicamp should have been, as opposed to like saying, well, I need 32

**[`1:08:03.760`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4083.76)** angles because I've got 32 different cameras or, you know, that kind of which is the old way of thinking about it's the programmer's way of thinking about it who doesn't really want to have to put the evidence saying, no, conceptually, um, even though we've got three cameras, the fact that we're only one camera on at a time in this a in this angle, so let's actually just have four angles.

**[`1:08:22.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4102.00)** We don't have to show off we've got multiple angles because we've got multiple cameras, you know. So let's just work out conceptually from an editing point of view how multicam works as opposed to how from a programming point of view, which is the way that multicam used to work.

**[`1:08:33.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4113.60)** Right. If we're if we're really lucky, if Apple think it's important, then round shipping will happen. I mean the catch, of course, with round shipping for motion itself is the fact that as motion isn't really that popular, hasn't really caught the mind, the pe the attention of enough motion graphics people, or people haven't said, here's a recipe to solve a general editing problem that requires a bit of round tripping into motion and back again that is comfortable for people.

**[`1:08:59.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4139.28)** Then there's less incentive for Apple to do it. But maybe because of the collaboration stuff, maybe because they want, you know, iCloud to be eventually sold to editors and still for collaboration, then, you know, a plugin or a motion projects are really small. So that's the kind of thing that could be shared using uh iCloud and collaboration and stuff like that, like like um, you know, iWork, as it used to be called and stuff like that.

**[`1:09:26.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4166.24)** So there's hope there, but I kinda like the idea of sending a secondary storyline to motion. See, not just a clip, a a conceptual unit. Because we're used to with round shipping to say it's a single clip that we're doing stuff with, because we as editors, I think you like programmers and programmers think, well, you only want to use one clip at a time anyway.

**[`1:09:48.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4188.16)** Or in the case of After Effects, it's like, well, obviously you wouldn't want to have a Adobe timeline as a layer, because why wouldn't want to do that? Whereas if you think like an editor, you go, no, conceptually I want an Adobe timeline to be a layer in After Effects because I want to process it as a single concept from a conceptual point of view.

**[`1:10:06.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4206.24)** So if if we're really lucky, um, a secondary style timeline will be a thing or even a multicam. Imagine if you had a multicam clip could be sent to motion and then conceptually motion knew what a multicam cam clip was and there would be multiple clips of multiple angles and that will be accessible inside Motion and then back again.

**[`1:10:26.720`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4226.72)** So there is a possibility, once Apple finds the key to solving, promoting Motion, that maybe another key, essentially, I don't know, it's almost like if um you could say motion doesn't work on its own, but if you've got Final Cut Pro 10, it makes Final Cut Pro 10 do this, but it's not for everybody.

**[`1:10:46.240`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4246.24)** It's for people who can conceptually handle doing these kind of things. The people who are doing sizzle reels, people who are doing that kind of stuff, but not full-on motion graphics designers, but editors who just want to kind of move out one level, I suppose, to motion, or move in on one level, depending on how you look at it really.

**[`1:11:03.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4263.84)** So Alex, if you were gonna make a prediction of what we're gonna see in the next dot dot release, uh n not 10.2, but 10, it'll be 10.1.2, uh, what do you think we're gonna see next? It's I would say

**[`1:11:20.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4280.40)** I don't know. there's less clues, it's less easy these days. Um, because the Federal Cut uh 10 1 also improved the timeline, it made it smoother that through edits are better, those kind of things. So I would say the timeline has had a little bit of a a bit of a refresh as well for people that talk about it very much because of just the little things to do with editing audio and split edits and stuff like that's a little bit nicer.

**[`1:11:43.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4303.44)** So I think it is the effect section that might be next. Not well so that's next on a on a on a longer term level. I would say supporting developers who want to do interesting things with um XML and creating stuff that is about creating new projects and events and improving the timeline, adding maybe an Apple script menu, that kind of thing.

**[`1:12:04.560`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4324.56)** Apple adding an Apple script menu which makes uh Final Cut Pro 10 a bit more controllable by other apps, or uh adding a menu that does a bit more in terms of um working with external apps, that probably is a thing, although it sounds very old fashioned to think in terms of AppleScript, there is an Apple script, you know, icon inside Final Cut Pro 10.1.

**[`1:12:22.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4342.40)** And there's and the weird thing is about if you look at the new version of pages and um work, uh sorry, and and and stuff like that, there's a bit more kind of that stuff is being exposed and controllable. So it may be that there may be a bit more automation access.

**[`1:12:39.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4359.12)** I mean, this comes from making it accessible for people with disabilities. So that's really cool. So once you get people who have opening opening the editor up to people who don't have great use of their hands or maybe the or whatever it happens to be. To make Final Cut Pro 10 bigger for the people who need to tell stories.

**[`1:12:57.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4377.12)** That's really cool. And that side effect of that kind of scriptability and accessibility would be controlled for the rest of us in terms of a single menu command that'll do maybe do lots of things in the old kind of scripting way. So that would be a good thing that maybe people haven't really been considering much earlier.

**[`1:13:12.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4392.40)** And maybe, of course, the old um hey, I've got the same libraries, you've I've got a very similar library to you. I've got all my media external, you've got your media external. Let's do this online and let's have some online screen sharing while we edit away.

**[`1:13:26.160`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4406.16)** So So these are possible areas in the future, but maybe the accessibility slash scriptability side of things may be coming a little sooner than people have been wanting. It's a bit like, you know, it's the way that Apple works, is the fact that people will say, I want this feature, that feature, and then they'll bring out something else that people go, oh yeah, I want that more.

**[`1:13:44.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4424.80)** Yeah, or they may go, okay, well, that's nice. Nobody's asking for that, but I don't know why you give them us that. That's good. Thank you. And then is the months go up here, people go, oh, right. Okay, I know this is supposedly for people with disabilities, but I realise now that if I use something like, yeah, to use the old one, you know, quick keys for the 21st, 21st century, those kind of stuff, then that'll it's it's like, as I said, Apple have convinced the non-professional editors, the people who

**[`1:14:15.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4455.60)** have pros to do stuff to get into Final Cut Pro 10. That battle um it seems to have been won in terms of what they're doing. We'd never know yeah yeah we'd never know about it because we're not in that's a different bubble from us. But this stuff about saying fight that Final Cut Pro 10 1 now works with um ex clips that haven't actually are still recording.

**[`1:14:35.680`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4475.68)** That thing to do with you know, live sports sizzle reels and stuff highlight reels can now be done in that's a really odd people a thing to go for. It's almost like they've got some quite interesting workflow cases. That actually has been something that that uh you could do in Final Cut 7 as well.

**[`1:14:53.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4493.04)** If you if you used uh what a uh episode had a gizmo that would allow you to do that not episode but uh telestream. Yeah, so you've got these various kind of expensive boxes that are making QuickTime files longer and longer. And uh now Final Cut Pro 10 doesn't have a problem with that.

**[`1:15:09.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4509.60)** It doesn't say, wait a minute, this file isn't finished yet, I'm not gonna touch it. It's more like, okay, Final Cut Pro 10 1 is in the world of handling that sort of thing. And so and obviously Peter Wiggins, who has uh who is uh is part of fcp.co.

**[`1:15:24.400`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4524.40)** He is from the you know UK scene of editing packages for uh live uh sport and stuff like that and editing stuff while it's being shown. Um So it's uh an odd people to go for. It's almost like they're saying, okay, we've got editors to like Final Cut Pro 10 1 the or new editors or future editors or, you know, as I say, the underground now is going to be um compromised by the mainstream in about two or three years' time.

**[`1:15:51.520`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4551.52)** So if the underground now, what software are they using? Well, they're not using Avid, and they may be using iMoving and Final Cut Pro 10. And those are the people who are going to be coming along and saying, Well, I don't care what's professional. I like using this app.

**[`1:16:03.840`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4563.84)** Um, hey, professionals, you have to let me use it. Um, so so th that's that kind of like g the again, that's how Avid took over from edit from film and how Final Cut Pro and Seven sorry, Final Cut Pro's classic turned over took over from Avid.

**[`1:16:19.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4579.20)** It's like amateurs who were still had lots of power started taking over. So that th that is kind of in tr in play in terms of Final Cut Pro. So the questions they seem to be going, okay, let's not go for the mainstream workflow folks, let's go for the people who've got weird special cases.

**[`1:16:39.920`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4599.92)** Let's kind of saying, let's make Final Cut Pro a bit sexier to the people who are doing quite odd XML workflows like that. So it's not the mainstream avid, hey, let's make a TV show, let's make a movie. It's much more these other special cases where, you know, Premiere and I would are pretty good at, but uh Final Cup is like, oh, let's read, let's look at that again.

**[`1:17:00.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4620.80)** Let's do it in a slightly different way. And as you referred to, that company 10.1 in the UK creating that document about all those different workflows. That is a very important document in from a political point of view. The kind of where people are doing quite obscure things and going, Hey, Final Cut Pro 10 is the plumber's, is the workflow supervisor's new favorite.

**[`1:17:24.880`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4644.88)** It's like, hey, I'm a workflow consultant. And I I'm gonna go in and say to people, my secret weapon, which you haven't taken seriously yet, is Final Cut Pro 10. And people go, what? It says, look, I've been doing workflows for 10 years, 15 years, and I haven't seen anything.

**[`1:17:41.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4661.44)** I know I I'm not going to sell you necessarily on Final Cut Pro 10 itself, but from a workflow perspective, from a you know, working with lots of extra editors for doing stuff to do with reality TV and having huge shooting ratios 100, 200, 30 to 100 to 1, right, I think, which is of course is the future, which I think is terrible.

**[`1:18:00.800`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4680.80)** Um in terms of shooting ratios, and I'm not even talking about reality TV. Right. Um, Final Cut Pro 10 is the future when it comes to that in terms of reviewing too much footage because editors eventually are going to have to review too much footage with the shooting you know where you've got a b and c and d cameras on drama with 10 15 20 30 text was hey it's all free.

**[`1:18:23.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4703.28)** it doesn't matter. we've got multiple cameras. Who cares if the editor who cares if the editor hasn't got the transfer? into You pay an editor to watch through it all. Yeah, and then the answer is, hey, editor, don't look at just look at the circle takes, trust us.

**[`1:18:35.280`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4715.28)** And the editor going. We don't know what I do. How dare you say look at the circle text? You have no idea. You have no idea even what you've shot. I'm gonna tell you what you've shot, that's my job. I'm the editor. Yeah, very good. So So anyway, I think uh um eventually people will go, I think Final Cut Pro 10, I'm not saying everybody, but a good number of will say it's I I would say people will start using Final Cut Pro 10 despite the fact it doesn't have layers.

**[`1:19:03.200`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4743.20)** And everything else will be so good, they'll just go, I'm gonna have to bite the bullet and deal with the fact that I don't have my I don't have my layers because so much of the rest of it is modern. It is political politically fits into the way that TV is made, the way that movies are made or online video is made.

**[`1:19:19.600`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4759.60)** It fits into that so much better than the other guys. So I'm gonna have to bite the bullet and deal with the fact that for some reason those nuts at Apple don't want don't want me to have my favorite layers. I think I think less and less uh more and more people are thinking less and less about the the lack of the layers.

**[`1:19:35.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4775.44)** Alex we should wrap this up this is going too long. Um how do people uh follow you get tell people how to find you on the Twitter and your blog and all that stuff. Um, the main way of getting to seeing what I'm doing is Alex4D on Twitter, A-L-E-X, the number four, the letter D.

**[`1:19:51.360`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4791.36)** That's the thing where I'm kind of on most of the time and tweeting away and stuff like that have a great Twitter feed for sure. And I'll get back to the blogging soon and add stuff there. I haven't been doing it for a little while yet.

**[`1:20:02.000`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4802.00)** And so I'll get back to that. It's uh yeah, yeah, so Alex4D, if you do a search for for that on the internet, I think they're nearly all me. So come on over and um got lots of um free plugins at alex4d.com and that links to my um old plugins list as well when there's lots of those are file operator.

**[`1:20:19.920`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4819.92)** Cool. Alex, thank you so much for your time. We appreciate it. Thank you. Have fun. So that's Alex, Alex Gollner at alex4d.com. I cannot recommend his plugins more. I love I love them. I've been using them. I, you know, I I didn't go crazy and download them all.

**[`1:20:38.960`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4838.96)** I know some people do that. But I keep going back to his blog to see, you know, and and I'm also finding that like if I have a problem, there's a good chance that Alex is already dealt with it, so it's worth uh you know taking a look at his blog.

**[`1:20:53.440`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4853.44)** So uh once again thanks for listening. Appreciate uh the input. If you know somebody who should be on the grill let me know. Um, I will say that probably the hardest thing about doing a podcast is um scheduling and booking people. It's really hard. It takes it takes a lot of time.

**[`1:21:11.120`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4871.12)** There's a lot of emails and, you know, I'm pretty busy in my normal day job cutting pieces for clients, and so I'm I I will say I'm much better at editing than I am at email. So um yeah, maybe there's a maybe there's a place for an intern there.

**[`1:21:27.040`](https://cdn.fcp.cafe/grill/FCG022-Alex-Gollner.mp3#t=4887.04)** At any rate, um that's it for this episode. Uh this is the Monday episode, and uh we will see you again on Friday of this week. Later later
