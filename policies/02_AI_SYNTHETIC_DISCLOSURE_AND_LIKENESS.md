# 02 — AI, Altered/Synthetic Content Disclosure & Likeness Policies

> **Effective Basis:** YouTube Altered or Synthetic Content Disclosure Policy + Automated C2PA/SynthID Detection + Creator Likeness Detection & Synthetic Face/Voice Privacy Complaint Framework (2025–2026).

---

## 1. Core Stance: AI-Assisted vs. AI Slop

YouTube's official leadership and policy stance separates **AI as a creative tool** from **AI as a spam factory**:
- **Permitted & Monetizable:** Using AI to assist brainstorming, research synthesis, custom art/visuals, sound cleanup, editing workflows, or narration **within a human-directed, original, varied creative process**.
- **Penalized / Demonetized:** Automated, mass-produced, generic, templated AI output ("AI slop"), deceptive deepfakes, or undisclosed realistic synthetic media.
- **Important Truth:** Applying the mandatory AI disclosure label does **NOT** reduce algorithmic reach or disqualify a video from YPP monetization. However, **failing to disclose** realistic AI content can lead to YouTube force-applying a permanent label, removing the video, suspending YPP monetization, or issuing penalties.

---

## 2. Mandatory Disclosure Rule ("Altered or Synthetic Content" Checkbox)

During every upload in YouTube Studio, creators must answer whether the video contains **realistic** altered or synthetic content.

### MUST Select "Yes" (Disclosure Required) When:
1. **Realistic people doing/saying things they didn't do:**
   - Face-swapping a real person onto another body.
   - Generating a realistic synthetic voice clone of a real person (living or historical/recent public figure) to narrate or speak words they never actually said.
2. **Altering footage of real events or real places:**
   - Editing real footage to make it look like a real building caught fire, a real city was flooded, or a real street event turned violent.
3. **Generating realistic scenes that never happened:**
   - Photorealistic AI video/imagery depicting a fake breaking-news event, fake disaster, fake historical footage presented as real archival film, or fake realistic conflict/crisis.

### Does NOT Require Disclosure ("No" Is Fine) When:
1. **Production & workflow assistance:** Using AI for brainstorming, outlines, script drafting, titles, descriptions, tags, or thumbnail ideation.
2. **Basic post-production enhancements:** Color grading, beauty/lighting filters, background blur, noise removal, audio mastering, auto-captions/translations.
3. **Clearly unrealistic, animated, or fantastical visuals:**
   - Stylized cartoons, 2D/3D animation, anime, clearly illustrated art, sci-fi/fantasy worlds (e.g., flying dragons, surreal visual metaphors, stylized historical illustrations that no reasonable viewer would mistake for real camera footage).
4. **Minor visual effects** that do not mislead viewers about real people, real places, or real events.

> **Decision Rule for Our Workflows:**  
> Ask: *"Could an average viewer reasonably mistake this visual or voice clip for real documentary footage or a real person's actual speech?"*  
> - If **YES** -> Check **"Altered or synthetic content = Yes"** in YouTube Studio AND keep the framing transparent (never pass synthetic re-enactments off as real archival footage!).  
> - If **NO** (clearly stylized/illustrated/animated/original voice) -> No disclosure required.

---

## 3. Where Disclosure Labels Appear & Auto-Detection

### Label Placement
- **Standard realistic AI content:** Label appears in the **expanded description** (or directly beneath the video player / above expanded description on long-form).
- **Sensitive topics** (health, news, elections, finance, public safety): A **more prominent label** appears directly on the video player itself.
- **YouTube Shorts:** Label renders as a **direct overlay** on the Short.

### Automated Provenance & Detection (C2PA & SynthID)
- YouTube automatically scans uploads for **C2PA Content Credentials** metadata, **Google SynthID** watermarks, native YouTube AI generation tags (Veo / Dream Screen), and internal photorealism classifiers.
- If a creator omits the checkbox on photorealistic synthetic content, YouTube can **automatically apply the label** without creator consent.
- Labels backed by embedded C2PA metadata, native YouTube AI tools, or Trust & Safety manual review **cannot be removed** by the creator.
- **Repeatedly failing to disclose** realistic synthetic content risks video takedowns, YPP removal, or account penalties.

> **Critical Warning for AI Video Generators:** Never attempt to deliberately deceive viewers by fabricating "leaked footage," "real CCTV," "breaking news clips," or "real celebrity interviews" using AI video/voice models. Even with a disclosure checkbox, deceptive fake news/scams violate Community Guidelines and cause instant strikes or termination.

---

## 4. Synthetic Likeness, Voice Cloning & Privacy Complaints

### Expanded Privacy Takedown Policy (Face & Voice Simulations)
Any individual (private citizen or public figure) can file a **YouTube Privacy Complaint** requesting removal of AI-generated or altered content that realistically simulates their **face or voice**.

YouTube evaluates complaints using these factors:
- Whether the content is realistically altered or synthetic and identifies the complainant.
- Whether the AI use was disclosed.
- Whether it qualifies as genuine **parody, satire, or public interest** (higher bar for public figures).
- Whether a public figure is depicted engaging in **sensitive behaviors** (endorsing a product/scam, political campaigning, illegal/violent acts, hate speech).

**Crucial Enforcement Rules:**
- **Labeling does NOT immunize against privacy takedowns.** Even a properly labeled AI video using someone's face or voice without permission can be removed.
- **48-Hour Cure Window:** Upon a valid privacy complaint, YouTube typically gives the uploader **48 hours** to act.
- **Setting the video to "Private" does NOT satisfy a privacy takedown** (since it can be switched back to Public). You must permanently delete the video or blur/cut/mute the offending likeness/voice via YouTube Studio Editor.
- Repeated privacy/impersonation offenses escalate into account restrictions or channel termination.

### Automated Creator Likeness Detection (YouTube Studio)
- YouTube operates an automated **Likeness Detection** system (similar to Content ID for faces, expanding to synthetic voices).
- Enrolled creators (18+, verified with government ID + video selfie) automatically receive alerts whenever another channel uploads video matching their facial likeness, allowing rapid takedown requests.

---

## 5. Strict Guardrails for Our AI-Assisted Channels

| Component | Strictly Forbidden (High Risk) | Safe & Compliant Practice |
| :--- | :--- | :--- |
| **Voice / Narration** | Cloning any real celebrity, journalist, news anchor, politician, or other YouTuber's voice without written license; monotonous robotic TTS with zero human pacing | Licensed custom/brand voice actor, original human voiceover, or ethically licensed synthetic voice with human pacing, script rhythm editing, and zero celebrity mimicry |
| **Visuals / AI Video** | Fake "breaking news" / fake "real CCTV" / deepfaked real people endorsing products or saying fabricated quotes; reusing identical visual templates every upload | Stylized visual storytelling, custom art direction, varied compositions, transparent re-enactment framing when depicting history, and proper disclosure whenever visuals look photorealistic |
| **Scripts** | Copy-pasting raw LLM output full of generic AI clichés (`delve into`, `tapestry of`, `yet beneath the surface`, `untold story of`) and fixed 4-beat skeletons | Human-directed research, original angle/thesis, varied narrative structures, aggressive de-slopping/humanization, and zero recurring 5-gram boilerplate across videos |
| **News / Finance / Health / History Topics** | Presenting AI-generated fabrications as verified facts; using an AI persona on sensitive topics without strict editorial sourcing (`AI persona on a sensitive topic` reviewer flag!) | Verified primary sources cited transparently, accurate fact-checking, clear human editorial accountability in channel About & script voice |
