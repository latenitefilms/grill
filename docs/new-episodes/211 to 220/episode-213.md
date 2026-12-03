---
label: Episode 213
---

# FCG-213: FCP Needs Better Color Science - Jeff Greenberg

## Description

Jeff Greenberg returns for a discussion about color science and the capabilities Chris wants Apple to add to Final Cut Pro. The conversation revisits a topic that has repeatedly come up with other editors and guests.

---

## Watch

https://www.youtube.com/watch?v=mMuRVe3tV0Q

---

## Download

- [Audio (M4A)](https://cdn.fcp.cafe/grill/youtube-mMuRVe3tV0Q.m4a)

---

## Featuring

- Chris Fenwick — Host
- Jeff Greenberg — Guest

## Production credits

- Douglas Orr — Executive producer
- Paul Kovacs — Associate producer
- Markus Rytilahti — Associate producer

---

## Transcription

Transcribed from YouTube’s automatic English captions. Select a timestamp to play that part of the episode.

**[`00:00.240`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=0s)** The world has moved on from LUT-based workflows. What we need is color management. Color management is just simply instead of relying on a lookup table to restore the way things look, we're going to just go back to the elemental color science truncating nothing. Okay, I feel weird doing this. Uh I just got home from being on vacation and uh I'm a little behind.

**[`00:27.519`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=27s)** I was very ahead on recording episodes and then I got lazy and I'm a little bit behind now. So, um I don't have a new episode for you this week, but I've had multiple conversations in the last week about color science and it took me back to an episode uh which episode it was episode 204, the fourth episode with Jeff Greenberg.

**[`00:52.079`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=52s)** And I decided I wanted to replay a section of this episode because it's really good. Jeff really knows his color science and there's other people that I want to talk to, but I'm having a hard time like connecting with people. So, um, a message to the people that watch this show. You know, I consider you guys partially the producers of this show.

**[`01:13.840`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=73s)** So, if you ever have ideas or you want to help me hook up interviews that you want me to do, please do that. Now, I also want to say thank you so much for people who have been responding to our uh let me think put my little graphic up here to my little QR code here uh for supporting the show this week.

**[`01:33.439`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=93s)** There's been plenty of support and I want to read you the the people that have supported the show. First of all, we have Marcus and I apologize Marcus I don't know how to pronounce your name. Ry Ritalati Ry Ray Ritalati I apologize. Uh his comment is thanks thanks for doing the great podcast and have a good one.

**[`01:54.240`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=114s)** Thank you Marcus for that. Marcus donated $10. Now I've always said highest donor every week gets to be the executive producer. You missed out Marcus. Maybe better luck next time. Uh another uh donor was Paul Kovac and Paul's comment was just thanks. You know, you could say more than that if you want.

**[`02:14.800`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=134s)** Paul, uh, Paul donated $27.16. I have to assume that's probably a conversion thing. You probably did like, you know, €20 or whatever and it just converted whatever. But the uh, the executive producer this week is Doug or and Doug's comment was, "Love the grill being back. Was a guest back in the day.

**[`02:40.720`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=160s)** Later later." Oh, that's funny. That's what I say. So, hey Doug, maybe you'll have to be on again. And Doug donated 100 bucks. That makes you executive producer of this episode of The Grill. So, also doing a little bit different background here because this is I wanted this to look different than the rest of the show.

**[`02:56.560`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=176s)** I did the blue background on that. So, uh I don't know. What do you think of the purple? Maybe you can comment on that. Um, so let's revisit our discussion about uh ACES, the uh color science stuff with uh Jeff Greenberg from episode 4. Number one for me, number one that you can't see as well I would say is color.

**[`03:23.360`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=203s)** The world has moved on from LUT-based workflows. What we need is color management. Color management is just simply instead of relying on a lookup table to restore the way things look, we're going to just go back to the elemental color science, truncating nothing because a lot truncates your material. It's it's like you transferred your money to pesos and now you're working in pesos and at the end we got to convert back to the dollar.

**[`03:49.840`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=229s)** You're losing stuff. I can get more complex than that, but that the the color

**[`03:55.680`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=235s)** Well, let's get tools. Let's get a little more complex because \[clears throat\] I think I think that

**[`04:02.640`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=242s)** in general education gets truncated to borrow your word um when we get uncomfortable and I think sometimes and that's why I want to have these conversations that last you know 45 minutes or an hour \[clears throat\] because we can get into the details and the nitty-gritty. So let me see if I understand and correct me where I'm wrong.

**[`04:22.639`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=262s)** You say color in Final Cut is uh truncated because we've moved beyond a LUT, I think. Would you say a LUT-based color science?

**[`04:32.960`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=272s)** LUT-based workflow. What we should be doing is paying attention to the color science.

**[`04:38.400`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=278s)** Let’s get to that for a second. So, so a LUT-based workflow assuming we are shooting in some sort of raw footage we have or log actually raw and log are different right Right.

**[`04:52.479`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=292s)** Okay. See, I get confused by that. So, if we're shooting in a log based uh footage, I have to bring that in. It's the classic thing. You look at it and you're like, "Oh, that that doesn't look quite right." You apply the L, the lookup table. It says, "Oh, when I see this color, I'm going to change it to this color.

**[`05:13.120`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=313s)** When I see this color, I'm going to change a lookup table." And then all of a sudden, you when you apply the right L, and those of us who don't know what we're doing, we're going, "Oh, that looks horrible. Oh, that looks horrible. Oh, that looks good. I'll go with that. Okay. So, that's what you're talking about in terms of a Lutbas based workflow.

**[`05:28.800`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=328s)** And you're saying that as whereas an idiot like me looks at and go, "Oh, look at me. I'm so I'm so advanced. I'm using LUTs." You're saying, "No, you're living in the past." Correct.

**[`05:40.639`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=340s)** Absolutely correct. And one indicator, one indicator of this is the Academy of Motion Arts and Sciences,

**[`05:49.520`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=349s)** okay,

**[`05:50.000`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=350s)** has a whole system called the ACES that's like now almost a decade old or over a decade old.

**[`05:55.759`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=355s)** What is the word again? EITS.

**[`05:57.919`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=357s)** Aces.

**[`05:58.880`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=358s)** Oh,

**[`05:59.360`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=359s)** the Academy Cinema Encoding System.

**[`06:02.160`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=362s)** Okay.

**[`06:02.960`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=362s)** Okay.

**[`06:03.280`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=363s)** So, so like let me give you let me give

**[`06:06.000`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=366s)** So, like the card aces.

**[`06:07.520`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=367s)** Yeah, you got it. So, let me put this into real practical. Okay,

**[`06:12.160`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=372s)** that lookup table went to Rex 709 showing it up on your monitor.

**[`06:18.080`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=378s)** Okay,

**[`06:18.479`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=378s)** we both know that's a really tiny circle of color.

**[`06:22.479`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=382s)** We know HDR is way bigger.

**[`06:24.960`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=384s)** DCI. Yeah.

**[`06:26.160`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=386s)** So, so, and again, I'm I'm uh translating for the for people like me. So, we've all seen this sort of pattern of it's like a big triangle and in it you can see a bunch of colors and presumably there is a triangle that is so large that all the colors and available to humanity are in it and various systems like say Rex 709 will say see these colors these colors like right in the middle those are all the ones you get to use and HDR it's a much bigger selection that we and select from.

**[`07:02.560`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=422s)** Okay, so I'm just translating.

**[`07:03.759`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=423s)** I think you've got it. I think you got it exactly. And the problem is the lookup tables start you there. Color science.

**[`07:12.479`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=432s)** So the lookup table science that that I look at the log, it takes me to just the tiny Rex 709. Are there not lookup tables that translate to HDR?

**[`07:26.160`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=446s)** Yes, but I want to keep this. We HDR is really a publishing space. It's like what we go out to. And I want to try and stay out of the weeds, but just the real base concept is we've now translated everything small.

**[`07:41.199`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=461s)** And then I'm going to ask you a different question. If it's poorly shot, does it get translated? Okay. And something that's underexposed or overexposed through no fault of your own because I know I know when it comes to operating a camera, you owned my behind. Not just today, but 20 years ago, okay?

**[`08:01.120`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=481s)** And like I went to traditional film school. I I shot on Aries and I shot on a Claire and stuff, but I knew as soon as I left film school, nobody was going to put a camera in my hand for good reason, right? It just took me too long to do the translation.

**[`08:15.440`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=495s)** One more second. So, if you're if the footage isn't what that \[clears throat\] lookup table expects, you're dead in the water.

**[`08:24.080`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=504s)** Yeah. you've not only converted, but you've converted and can't recover. So, without it getting tremendously complex and getting it back to what's Final Cut's missing. Um, there's no thinking space that's wider than 709 conversions until the very and the goal would be to leave everything in just a float, which doesn't it's too big, but float space where all the data is just always there until the very very last step.

**[`08:53.680`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=533s)** and Resolve gets you that. And coming up, Adobe Adobe really has that right now in Premiere, but it gets even better in October. Okay. So, let's explain. So in you're saying in the resolve

**[`09:12.000`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=552s)** and I enjoy the definite article the in in the resolve uh we're not using LUTs or some people use LUTs but there's a way to use aces instead of LUTs. I'm going to say to you that at the end of the day of color correction the truth is whatever you put up if it looks good you're fine.

**[`09:34.800`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=574s)** Nobody's gonna take you to color jail. Nobody's going to say it's it's not when everything works fine that's an issue. It's when you have to work with others and it's when you want it to look as good as possible and as be as flexible as possible.

**[`09:49.440`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=589s)** So let let me do a quick side story here. Uh I learned this I I can remember shopping for like color critical monitors and you know all the different companies and whatnot. And this was uh a long time ago when I still did work for Apple. They've long since decided they don't want to have anything to do with me.

**[`10:10.800`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=610s)** That's fine. Uh and but I remember that every person I worked for at Apple and we worked for uh education, small business, pro apps. I think those are the three divisions that we worked for. Uh well, we had to submit everything to Markcom. Um the only thing that mattered to them, like the final buy off was somebody sitting in their office looking at my video on their MacBook Pro.

**[`10:47.519`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=647s)** And if it didn't look good there, they didn't care. So, why do I have to go spend $12,000 on a color critical monitor when the final buy off is going to be somebody's MacBook? If it doesn't look good there, it doesn't matter. You Well, your thing is not set up properly. They don't It's like this is where I'm going to watch it.

**[`11:07.279`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=667s)** It has to be good here. Except that when you go and you open up your displays, you get that color adjustment and there are 45 things there. You have no idea what that end user has done. Did they leave it at the defaults that Apple shipped it with, which is at, you know, 1500 nits on the the MacBook Pro?

**[`11:27.600`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=687s)** Way brighter than you would like. The the thing is, Chris, we at some level we need to have a place of confidence. And in the color critical world, they go, look, I'm going to check it on my iPad Pro. I'm going to check it on an iPhone. I am not going to buy 45 different Android devices to check it on.

**[`11:51.120`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=711s)** I'm not going to buy three different t What I am going to do is say, "Hey, this Flander scientific monitor that I have over here that's connected where I've taken the entire pipeline of the computer experience, I know that this will look the same." And I trained myself to know what this looks like.

**[`12:10.720`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=730s)** I know guaranteed if it looks good here, I've now got Okay, now I know how it's going to have a relationship with that MacBook Pro, with that iPad Pro. But I have something I trust. I have something that is not subjective to user screw-ups. And the term by a wonderful human being on this planet, Robbie Carmen, is you can't control grandma's pink TV.

**[`12:40.160`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=760s)** cuz your grandma's got some vision troubles and she's tweaked the TV to be extra pink and you go to her house. Why does everything look wrong? I get that Apple internally wants things to look good on Apple devices. So do I. But you know, the idea of having something that is beyond trustworthy, no different than print,

**[`13:04.240`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=784s)** no different than Yeah. Let's back out of the weeds of whose monitor is set up like grandma's. So, in terms of this LUT workflow versus ACES workflow, whose fault is that at Apple that they're that they don't have the proper color tools? Or do they just not care? Does Apple just say, "We don't care about that.

**[`13:27.360`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=807s)** You got your three-way color correctors. Shut up. Be happy." Uh wh what is the who's at fault?

**[`13:37.200`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=817s)** And I don't mind and I don't mind naming names.

**[`13:40.160`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=820s)** So I'm going to say to you I'm way opaque to what goes on at one infinite loop or the spaceship. I'm legitimately where they're incorporated in Delaware, but I'm probably in one of the furthest spots from that in the country. Probably some tip of Florida or some tip of Maine. So I'm going to now tell you the way developer mindsets are is they have a list of things that they consider critical, right?

**[`14:06.959`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=846s)** A list of things that are considered difficult. And my guess is this is important but not critical and it lives in the lots of engineering needs to be redone. So it's

**[`14:19.680`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=859s)** Oh, you think it's at a core level like it can't be done because the base code of Final Cut

**[`14:25.279`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=865s)** never never say something can't be done, right? No, no, no. Let me finish the sentence. It can't be done because the base code of Final Cut is written in such a way that it can't implement this level. No,

**[`14:39.360`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=879s)** no, they just are choosing not to time. I think it's the amount of time and difficulty in the engineering makes it a bigger hill than other items that they consider of higher priority and the people who are using the tool consider it a lower priority. Hey, once again, I want to thank the producers this this uh episode.

**[`15:00.959`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=900s)** Also, Doug our thank you so much for the support. Remember, you too can be executive producer if you donate the most using the uh the little number there. Uh thank you Jeff Greenberg. Always a great friend and we will be back next week with a new episode. Thanks for listening and uh supporting the show.

**[`15:22.000`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=922s)** Take care.

**[`15:26.320`](https://www.youtube.com/watch?v=mMuRVe3tV0Q&t=926s)** It stop.
