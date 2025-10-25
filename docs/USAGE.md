# 📖 Usage Guide - Gemini Image Bot

**Project: Gemini Image Bot (Nano Banana)**  
**Author: Amin Davodian (Mohammadamin Davodian)**

Complete usage guide with examples and best practices.

---

## 🚀 Getting Started

### First Steps

1. **Start the Bot**
   - Find your bot on Telegram
   - Send `/start` command
   - You'll see the main menu

2. **Choose an Option**
   - 🎨 Generate Image - Create new images
   - 📝 Edit Image - Modify existing images
   - 📊 My Stats - View your usage
   - 📜 History - Browse past generations
   - ℹ️ Help - Get assistance

---

## 🎨 Generating Images

### Basic Text-to-Image

1. Click **🎨 Generate Image**
2. Select aspect ratio (e.g., 1:1, 16:9)
3. Write your prompt
4. Wait for generation (10-30 seconds)

**Example Prompts:**

**Simple:**
```
A cute cat wearing a hat
```

**Detailed:**
```
A photorealistic portrait of a ginger cat wearing a small wizard hat,
sitting on a velvet cushion in a cozy library, warm lighting from a
nearby fireplace, bokeh background
```

**With Text:**
```
A modern minimalist logo with the text "Nano Banana" in a clean
sans-serif font, on a white background, with a small banana icon
```

---

## 📝 Editing Images

### Image Editing Flow

1. Click **📝 Edit Image**
2. Send your image
3. Select aspect ratio (optional)
4. Describe your edit
5. Receive edited image

**Example Edits:**

**Adding Elements:**
```
Add a red scarf around the cat's neck
```

**Removing Elements:**
```
Remove the background and replace with a beach sunset scene
```

**Style Changes:**
```
Transform this photo into a watercolor painting style
```

**Color Adjustments:**
```
Make the image warmer, increase saturation, and add a vintage filter
```

---

## 🎭 Advanced Features

### Multi-Image Composition

1. Choose composition mode
2. Send 2-3 images
3. Describe how to combine them
4. Get composed result

**Example:**
```
Take the dress from the first image and place it on the model in
the second image, maintaining the lighting from the second photo
```

### Aspect Ratios

Choose the right ratio for your use case:

| Ratio | Best For |
|-------|----------|
| **1:1** | Instagram posts, profile pictures |
| **16:9** | YouTube thumbnails, presentations |
| **9:16** | Instagram/TikTok stories |
| **4:3** | Traditional photos, prints |
| **21:9** | Cinematic scenes, wallpapers |

---

## 💡 Prompting Best Practices

### Structure Your Prompts

**Good Prompt Structure:**
```
[Subject] + [Action/Pose] + [Environment] + [Lighting] + [Style] + [Camera/Details]
```

**Examples:**

**Portrait:**
```
A professional headshot of a business woman, confident smile,
in a modern office, natural window lighting, sharp focus,
captured with 85mm lens
```

**Landscape:**
```
A serene mountain lake at sunset, mirror reflections on water,
pine trees in foreground, golden hour lighting, wide-angle shot,
high detail
```

**Product:**
```
A minimalist ceramic coffee mug on a wooden table, top-down view,
soft shadows, clean background, studio lighting, commercial photography
```

### Keywords That Work Well

**Photography Terms:**
- close-up, wide-angle, macro, portrait
- bokeh, depth of field, sharp focus
- natural lighting, studio lighting, golden hour
- high resolution, 4K, detailed

**Art Styles:**
- photorealistic, hyperrealistic
- watercolor, oil painting, sketch
- minimalist, maximalist
- vintage, retro, modern

**Mood & Atmosphere:**
- cozy, dramatic, serene, energetic
- warm, cool, vibrant, muted
- professional, casual, elegant

---

## 📊 Managing Your Usage

### Viewing Statistics

Send `/stats` or click **📊 My Stats** to see:
- Total images generated
- Daily usage (resets daily)
- Success rate
- Token consumption
- Average generation time

### Usage Limits

Default limits (configurable by admin):
- **50 images per day**
- **10 images per hour**

When you hit a limit:
- Daily limit: Wait until tomorrow
- Hourly limit: Wait up to 1 hour

### Generation History

View your history:
1. Send `/history` or click **📜 History**
2. Browse through pages
3. See prompts, timestamps, and results

---

## 🎯 Tips for Best Results

### Do's ✅

- **Be specific and descriptive**
- **Use proper grammar and punctuation**
- **Include lighting and camera details**
- **Mention the mood you want**
- **Use photographic terminology**
- **Specify aspect ratio for your use case**

### Don'ts ❌

- **Don't use just keywords** ("cat, hat, blue")
- **Don't be too vague** ("make a nice picture")
- **Don't use contradictory descriptions**
- **Don't expect perfection on first try**
- **Don't upload copyrighted images without rights**

---

## 🎨 Example Workflows

### Creating a Logo

1. **Prepare your idea**
   ```
   I need a logo for a coffee shop called "Morning Brew"
   ```

2. **Write detailed prompt**
   ```
   Create a modern, minimalist logo for a coffee shop called
   "Morning Brew" with a stylized coffee cup icon, clean sans-serif
   font, warm brown and cream color palette, on white background
   ```

3. **Generate and iterate**
   - If not perfect, describe changes
   - "Make the text larger and bolder"
   - "Change the color to darker brown"

### Creating Social Media Content

**Instagram Post (1:1):**
```
A flat lay photograph of a workspace, MacBook, coffee cup,
notebook, and plant, minimalist aesthetic, natural lighting,
white desk background, Instagram-worthy composition
```

**Story Background (9:16):**
```
A gradient background transitioning from coral pink to orange,
smooth texture, vertical format, with space at the top for text
```

### Product Photography

**E-commerce:**
```
A high-resolution product photo of a silver smartwatch on a
white background, three-quarter view, studio lighting with soft
shadows, commercial photography, sharp detail on screen
```

**Lifestyle Shot:**
```
A person wearing a blue denim jacket, casual outdoor setting,
natural lighting, shallow depth of field, lifestyle photography,
focus on the jacket texture
```

---

## 🔧 Troubleshooting

### Generation Failed

**Possible causes:**
- Prompt violates content policy
- API temporarily unavailable
- Image too large (for editing)

**Solutions:**
- Rephrase your prompt
- Try again in a moment
- Use smaller images (< 10MB)

### Unexpected Results

**Common issues:**
- Result doesn't match prompt
- Wrong style applied
- Missing elements

**Solutions:**
- Be more specific in prompt
- Use clearer descriptions
- Try generating again with adjusted prompt

### Image Quality Issues

**If image is blurry or low quality:**
- Add "high resolution" or "4K" to prompt
- Specify "sharp focus" or "detailed"
- Use appropriate aspect ratio

---

## 📱 Mobile Usage

### Best Practices on Mobile

- Use voice-to-text for long prompts
- Save good prompts for reuse
- Download images immediately
- Use portrait ratios for stories
- Landscape ratios for posts

---

## 🎓 Learning Resources

### Prompt Engineering

Study successful prompts:
- Review your history
- Analyze what worked
- Build a prompt library
- Experiment with variations

### Community Examples

Check our examples folder:
- `examples/prompts/` - Successful prompts
- `examples/images/` - Result samples
- `examples/workflows/` - Complete workflows

---

## ⚙️ Settings & Customization

### User Settings

Access via **⚙️ Settings**:
- Default aspect ratio
- Notification preferences
- Language (if available)

---

## 🆘 Getting Help

### In-Bot Help

- `/help` - General help
- `/support` - Contact support
- `/cancel` - Cancel current operation

### Community Support

- GitHub Issues
- Telegram support group
- Email support

---

## 📈 Pro Tips

### Advanced Techniques

1. **Layered Descriptions**
   ```
   Foreground: A single red rose
   Midground: Soft bokeh of a garden
   Background: Warm sunset glow
   Lighting: Golden hour, backlit
   Style: Romantic, dreamy
   ```

2. **Negative Space**
   ```
   A minimalist composition with a small object in the lower right,
   vast empty white space, clean and simple
   ```

3. **Sequential Editing**
   - Generate base image
   - Edit to add elements
   - Edit again to refine
   - Build complexity gradually

### Time-Saving Tricks

- **Save templates** for common use cases
- **Batch similar requests** when planning content
- **Reuse successful prompts** with variations
- **Pre-select aspect ratio** before thinking of prompt

---

## 📝 Prompt Templates

### Portrait Template
```
A [shot type] portrait of [subject], [expression/pose],
[clothing/style], in [environment], [lighting type],
[camera details], [mood/atmosphere]
```

### Landscape Template
```
A [time of day] view of [location], [foreground elements],
[background elements], [weather/sky], [lighting description],
[composition style], [mood]
```

### Product Template
```
A [shot type] of [product], [angle/perspective], on [background],
[lighting setup], [additional props], [style/mood],
commercial photography
```

---

**Usage guide by Amin Davodian (Mohammadamin Davodian)**
