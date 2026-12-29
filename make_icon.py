from PIL import Image, ImageDraw, ImageFont
import os

def create_ico():
    # Create a sleek dark icon with a glowing AI aura ring
    img = Image.new("RGBA", (256, 256), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Outer glowing circle
    draw.ellipse([10, 10, 246, 246], outline="#3498db", width=16)
    # Inner filled gradient/circle
    draw.ellipse([30, 30, 226, 226], fill="#1e1e2f", outline="#2ecc71", width=8)
    
    # Draw an 'A' for AuraFlow
    try:
        # Try to use a default font, fallback if needed
        font = ImageFont.truetype("DejaVuSans-Bold.ttf", 120)
    except:
        font = ImageFont.load_default()
        
    draw.text((85, 55), "A", fill="#ffffff", font=font)
    
    os.makedirs("assets", exist_ok=True)
    img.save("assets/icon.ico", format="ICO", sizes=[(256, 256), (64, 643), (32, 32), (16, 16)])
    print("Icon generated successfully.")

if __name__ == "__main__":
    create_ico()
