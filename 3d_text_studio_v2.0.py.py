import colorsys
import os
import re
import sys
import tkinter as tk
from tkinter import colorchooser, filedialog, messagebox
import urllib.request
import customtkinter as ctk
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageTk

ctk.set_appearance_mode("Dark")
ctk.set_default_color_theme("blue")

# Apna GitHub Raw URL yahan dalein (Auto-Update ke liye)
GITHUB_UPDATE_URL = "https://githubusercontent.com"


def P(tag, mode, bhi, bmid, blo, fill, el, em, ed, glow, glit, fl):
    return {
        "tag": tag,
        "mode": mode,
        "bevel_hi": bhi,
        "bevel_mid": bmid,
        "bevel_lo": blo,
        "fill": fill,
        "ext_light": el,
        "ext_mid": em,
        "ext_dark": ed,
        "glow": glow,
        "glitter": glit,
        "flare": fl,
    }


STUDIO_PRESETS = {
    "01. 24K Royal Gold Glitter": P("#FFD700", "metal", (255, 255, 225), (245, 190, 35), (110, 60, 0), [(255, 240, 145), (225, 170, 35), (155, 100, 10), (250, 200, 65)], (255, 215, 65), (185, 120, 10), (70, 38, 0), (255, 190, 0, 115), True, (255, 248, 200)),
    "02. Luxury Diamond Silver": P("#E2E8F0", "metal", (255, 255, 255), (195, 205, 220), (55, 65, 80), [(250, 252, 255), (180, 190, 205), (105, 115, 130), (225, 235, 250)], (235, 242, 255), (130, 140, 155), (35, 42, 52), (200, 225, 255, 105), True, (235, 245, 255)),
    "03. Solid Bullion Gold": P("#F59E0B", "metal", (255, 252, 215), (250, 195, 25), (125, 70, 0), [(255, 245, 160), (255, 195, 15), (185, 125, 5), (255, 220, 80)], (255, 220, 75), (190, 125, 10), (80, 45, 0), (255, 180, 0, 130), False, (255, 240, 180)),
    "04. Rose Gold Glamour": P("#F43F5E", "metal", (255, 235, 240), (244, 145, 165), (120, 45, 65), [(255, 220, 230), (235, 130, 155), (165, 75, 95), (250, 175, 195)], (255, 170, 190), (180, 85, 105), (75, 25, 40), (255, 120, 150, 120), True, (255, 225, 235)),
    "05. Liquid Mirror Chrome": P("#94A3B8", "metal", (255, 255, 255), (160, 175, 195), (30, 40, 55), [(255, 255, 255), (140, 155, 175), (45, 55, 70), (230, 240, 255)], (240, 248, 255), (110, 125, 145), (25, 30, 40), (180, 210, 255, 95), False, (255, 255, 255)),
    "06. Clear Crystal Glass": P("#BAE6FD", "glass", (255, 255, 255), (185, 230, 255), (60, 130, 180), [(240, 250, 255), (175, 225, 250), (120, 190, 235), (220, 245, 255)], (210, 240, 255), (110, 175, 220), (35, 85, 125), (160, 225, 255, 120), False, (255, 255, 255)),
    "07. Frosted Blue Glass": P("#7DD3FC", "glass", (255, 255, 255), (125, 210, 250), (30, 95, 145), [(225, 245, 255), (135, 210, 245), (75, 155, 205), (185, 230, 255)], (175, 230, 255), (80, 155, 205), (20, 65, 105), (100, 200, 255, 135), True, (240, 252, 255)),
    "08. Emerald Tinted Glass": P("#6EE7B7", "glass", (240, 255, 250), (95, 225, 175), (15, 95, 65), [(215, 255, 240), (105, 225, 175), (45, 155, 115), (155, 240, 205)], (145, 245, 200), (55, 165, 120), (10, 60, 40), (70, 230, 165, 130), False, (235, 255, 248)),
    "09. Ruby Red Stained Glass": P("#FDA4AF", "glass", (255, 240, 242), (245, 110, 130), (110, 15, 30), [(255, 215, 220), (240, 95, 115), (165, 35, 55), (250, 145, 160)], (255, 135, 150), (180, 45, 65), (70, 10, 20), (250, 80, 105, 140), False, (255, 235, 238)),
    "10. Amber Whiskey Glass": P("#FCD34D", "glass", (255, 250, 230), (245, 175, 55), (115, 55, 5), [(255, 240, 195), (240, 165, 45), (175, 95, 15), (250, 195, 85)], (255, 195, 80), (185, 105, 20), (75, 35, 0), (250, 165, 35, 135), False, (255, 248, 220)),
    "11. Neon Tube Cyan": P("#00FFFF", "neon", (255, 255, 255), (0, 245, 255), (0, 110, 150), [(255, 255, 255), (210, 255, 255), (255, 255, 255)], (0, 245, 255), (0, 150, 200), (0, 45, 75), (0, 245, 255, 220), False, (210, 255, 255)),
    "12. Neon Tube Hot Pink": P("#FF00AA", "neon", (255, 255, 255), (255, 40, 180), (130, 0, 80), [(255, 255, 255), (255, 210, 240), (255, 255, 255)], (255, 60, 190), (180, 10, 120), (65, 0, 40), (255, 30, 175, 220), False, (255, 210, 240)),
    "13. Neon Tube Electric Green": P("#39FF14", "neon", (255, 255, 255), (60, 255, 40), (15, 120, 5), [(255, 255, 255), (215, 255, 210), (255, 255, 255)], (80, 255, 60), (25, 175, 15), (5, 65, 0), (50, 255, 30, 220), False, (220, 255, 215)),
    "14. Neon Tube Red Laser": P("#FF1E1E", "neon", (255, 255, 255), (255, 35, 35), (130, 0, 0), [(255, 255, 255), (255, 205, 205), (255, 255, 255)], (255, 55, 55), (185, 10, 10), (65, 0, 0), (255, 25, 25, 220), False, (255, 210, 210)),
    "15. Neon Tube Golden Yellow": P("#FFE600", "neon", (255, 255, 255), (255, 225, 0), (140, 105, 0), [(255, 255, 255), (255, 250, 200), (255, 255, 255)], (255, 230, 30), (195, 155, 0), (70, 50, 0), (255, 220, 0, 215), False, (255, 252, 215)),
    "16. Dual Neon Miami Vice": P("#00F0FF", "neon", (255, 255, 255), (0, 235, 255), (220, 0, 160), [(255, 255, 255), (210, 250, 255), (255, 215, 245)], (0, 240, 255), (235, 30, 175), (60, 0, 75), (230, 40, 185, 215), False, (235, 250, 255)),
    "17. Deep Gold Foil Emboss": P("#D97706", "emboss", (255, 252, 210), (235, 180, 30), (95, 50, 0), [(255, 235, 130), (215, 155, 20), (145, 90, 5), (235, 180, 40)], (225, 165, 25), (140, 85, 5), (45, 25, 0), (235, 170, 15, 100), False, (255, 245, 195)),
    "18. Deep Platinum Emboss": P("#CBD5E1", "emboss", (255, 255, 255), (205, 215, 228), (65, 75, 90), [(245, 248, 252), (190, 200, 215), (125, 135, 150), (215, 225, 238)], (210, 220, 235), (125, 135, 150), (40, 45, 55), (200, 215, 235, 95), False, (250, 252, 255)),
    "19. Royal Leather & Gold": P("#92400E", "emboss", (255, 240, 175), (230, 175, 35), (85, 45, 10), [(120, 55, 25), (85, 35, 15), (50, 20, 5), (105, 45, 20)], (230, 175, 35), (135, 85, 15), (35, 15, 5), (235, 175, 30, 105), False, (255, 240, 180)),
    "20. Velvet Maroon Emboss": P("#881337", "emboss", (255, 210, 220), (190, 45, 80), (65, 10, 25), [(165, 30, 60), (120, 15, 40), (75, 5, 20), (145, 25, 50)], (185, 45, 75), (110, 15, 35), (40, 5, 15), (180, 35, 70, 110), False, (255, 215, 225)),
    "21. Arctic Glacier Ice": P("#38BDF8", "glass", (255, 255, 255), (140, 225, 255), (30, 115, 165), [(245, 252, 255), (165, 235, 255), (85, 185, 235), (205, 245, 255)], (185, 240, 255), (75, 175, 225), (20, 70, 110), (120, 220, 255, 155), True, (235, 252, 255)),
    "22. Sub-Zero Frozen Frost": P("#E0F2FE", "glass", (255, 255, 255), (190, 235, 255), (70, 145, 195), [(255, 255, 255), (210, 242, 255), (145, 210, 245), (235, 250, 255)], (220, 245, 255), (125, 195, 235), (40, 95, 140), (180, 230, 255, 140), True, (255, 255, 255)),
    "23. Carved Mahogany Wood": P("#78350F", "metal", (235, 190, 140), (160, 100, 50), (55, 28, 10), [(215, 165, 115), (150, 90, 45), (95, 50, 20), (170, 105, 55)], (165, 105, 55), (105, 55, 22), (40, 18, 5), (0, 0, 0, 140), False, (245, 210, 170)),
    "24. Golden Teak Wood": P("#B45309", "metal", (250, 215, 160), (195, 135, 65), (80, 45, 15), [(235, 190, 125), (185, 125, 55), (130, 80, 30), (205, 145, 70)], (200, 140, 65), (135, 85, 30), (55, 30, 10), (0, 0, 0, 135), False, (255, 230, 190)),
    "25. Burnt Charcoal Wood": P("#44403C", "metal", (210, 185, 165), (110, 90, 75), (30, 22, 18), [(130, 105, 85), (80, 62, 50), (40, 30, 24), (95, 75, 60)], (115, 95, 80), (65, 50, 40), (20, 15, 12), (0, 0, 0, 155), False, (225, 205, 190)),
    "26. Inferno Fire & Lava": P("#EF4444", "metal", (255, 255, 190), (255, 130, 0), (110, 10, 0), [(255, 255, 140), (255, 160, 0), (230, 40, 0), (120, 0, 0)], (255, 150, 20), (190, 40, 0), (60, 5, 0), (255, 70, 0, 185), True, (255, 210, 120)),
    "27. Magma Crack Molten": P("#DC2626", "metal", (255, 220, 120), (235, 75, 15), (55, 15, 10), [(80, 40, 35), (255, 120, 10), (45, 25, 25), (230, 55, 5)], (255, 110, 15), (160, 30, 5), (35, 10, 5), (255, 80, 10, 175), True, (255, 210, 130)),
    "28. Emerald Jewel Glitter": P("#10B981", "metal", (220, 255, 235), (35, 215, 130), (5, 85, 45), [(200, 255, 225), (40, 200, 120), (10, 125, 65), (60, 225, 145)], (65, 235, 150), (15, 140, 80), (5, 50, 25), (20, 220, 120, 135), True, (210, 255, 230)),
    "29. Royal Sapphire Blue": P("#3B82F6", "metal", (225, 240, 255), (60, 140, 255), (15, 45, 120), [(210, 235, 255), (55, 135, 245), (20, 70, 175), (85, 165, 255)], (90, 170, 255), (25, 85, 195), (10, 25, 75), (40, 130, 255, 145), True, (215, 238, 255)),
    "30. Crimson Ruby Luxury": P("#DC2626", "metal", (255, 225, 225), (230, 45, 65), (95, 5, 15), [(255, 200, 205), (220, 35, 55), (140, 10, 25), (240, 65, 85)], (245, 70, 90), (160, 15, 30), (60, 0, 10), (235, 30, 50, 145), True, (255, 215, 220)),
    "31. Amethyst Royal Purple": P("#8B5CF6", "metal", (245, 230, 255), (165, 95, 250), (60, 20, 115), [(235, 215, 255), (155, 85, 245), (95, 35, 175), (180, 115, 255)], (185, 120, 255), (105, 45, 185), (40, 10, 80), (155, 80, 250, 145), True, (240, 225, 255)),
    "32. Antique Bronze Metal": P("#B45309", "metal", (255, 230, 195), (195, 125, 65), (75, 40, 15), [(245, 210, 170), (185, 115, 55), (120, 65, 25), (205, 135, 75)], (210, 140, 80), (135, 75, 30), (50, 25, 10), (190, 115, 50, 105), False, (255, 225, 190)),
    "33. Copper Shine 3D": P("#EA580C", "metal", (255, 235, 215), (235, 125, 70), (105, 35, 10), [(255, 220, 190), (225, 110, 55), (155, 60, 20), (240, 135, 80)], (245, 140, 85), (170, 70, 25), (65, 20, 5), (235, 115, 55, 120), False, (255, 230, 210)),
    "34. Dark Obsidian & Gold": P("#CA8A04", "metal", (255, 240, 170), (225, 175, 35), (80, 55, 10), [(75, 75, 85), (35, 35, 42), (15, 15, 20), (55, 55, 65)], (235, 185, 45), (130, 95, 15), (25, 20, 10), (255, 195, 30, 110), True, (255, 240, 180)),
    "35. Dark Obsidian & Chrome": P("#64748B", "metal", (255, 255, 255), (190, 200, 215), (45, 50, 60), [(70, 75, 85), (30, 34, 40), (12, 14, 18), (50, 55, 65)], (215, 225, 240), (110, 120, 135), (20, 24, 30), (190, 215, 255, 100), False, (240, 248, 255)),
    "36. Radioactive Toxic Lime": P("#84CC16", "metal", (245, 255, 210), (165, 240, 25), (55, 95, 5), [(235, 255, 185), (155, 230, 20), (95, 155, 10), (180, 245, 45)], (180, 250, 45), (105, 165, 10), (35, 60, 0), (150, 240, 20, 175), False, (235, 255, 195)),
    "37. Sunset Orange Gold": P("#F97316", "metal", (255, 250, 210), (255, 155, 30), (135, 45, 0), [(255, 235, 140), (255, 145, 25), (215, 65, 10), (255, 175, 55)], (255, 170, 45), (205, 75, 15), (75, 20, 0), (255, 130, 20, 145), True, (255, 235, 185)),
    "38. Champagne Pearl Gold": P("#FDE68A", "metal", (255, 255, 245), (245, 220, 165), (140, 115, 70), [(255, 252, 235), (240, 215, 155), (190, 160, 105), (250, 230, 180)], (250, 230, 180), (185, 155, 100), (85, 65, 35), (245, 220, 160, 110), True, (255, 252, 235)),
    "39. Holographic Rainbow": P("#EC4899", "metal", (255, 255, 255), (235, 140, 255), (60, 80, 160), [(255, 180, 220), (160, 235, 255), (255, 235, 150), (200, 170, 255)], (190, 230, 255), (210, 120, 235), (55, 35, 95), (215, 155, 255, 140), True, (255, 255, 255)),
    "40. Titanium Gunmetal": P("#475569", "metal", (235, 240, 248), (130, 140, 155), (35, 40, 50), [(210, 218, 230), (125, 135, 150), (65, 72, 85), (155, 165, 180)], (165, 175, 190), (85, 92, 105), (25, 28, 35), (140, 155, 175, 90), False, (230, 238, 248)),
    "41. Hot Pink Barbie Glitter": P("#F472B6", "metal", (255, 240, 248), (255, 85, 175), (130, 15, 75), [(255, 215, 238), (255, 75, 165), (185, 25, 105), (255, 125, 195)], (255, 120, 190), (195, 30, 115), (75, 5, 40), (255, 75, 165, 160), True, (255, 225, 242)),
    "42. Golden Red Royal Wedding": P("#B91C1C", "metal", (255, 245, 195), (245, 190, 35), (115, 60, 0), [(255, 165, 165), (210, 25, 35), (125, 5, 15), (235, 45, 55)], (245, 190, 40), (175, 110, 10), (65, 30, 0), (255, 175, 20, 130), True, (255, 242, 185)),
    "43. Turquoise Ocean 3D": P("#14B8A6", "metal", (225, 255, 250), (40, 215, 195), (10, 85, 80), [(210, 255, 248), (35, 200, 180), (10, 125, 115), (65, 225, 205)], (70, 230, 210), (15, 140, 130), (5, 50, 48), (30, 215, 195, 140), True, (220, 255, 250)),
    "44. Ancient Chiseled Stone": P("#78716C", "metal", (235, 232, 228), (155, 150, 145), (50, 48, 45), [(210, 206, 200), (145, 140, 135), (85, 82, 78), (165, 160, 155)], (165, 160, 155), (95, 92, 88), (35, 33, 30), (0, 0, 0, 150), False, (240, 238, 235)),
    "45. Retro 80s Synthwave": P("#A855F7", "metal", (255, 255, 255), (255, 90, 200), (40, 20, 110), [(255, 220, 245), (255, 80, 190), (90, 50, 220), (0, 225, 255)], (0, 235, 255), (180, 40, 220), (35, 10, 85), (255, 60, 190, 175), False, (210, 250, 255)),
    "46. White Carrara Marble": P("#F1F5F9", "emboss", (255, 255, 255), (225, 230, 235), (110, 115, 125), [(255, 255, 255), (220, 225, 232), (185, 192, 200), (245, 248, 252)], (235, 240, 245), (155, 162, 172), (65, 70, 80), (255, 255, 255, 90), False, (255, 255, 255)),
    "47. Carbon Fiber Racing": P("#1E293B", "metal", (240, 60, 60), (180, 25, 25), (40, 10, 10), [(60, 65, 75), (25, 28, 35), (45, 50, 58), (20, 22, 28)], (210, 35, 35), (110, 15, 15), (20, 20, 25), (220, 30, 30, 115), True, (255, 215, 215)),
    "48. Candy Apple Gloss Red": P("#EF4444", "glass", (255, 255, 255), (245, 45, 45), (115, 0, 0), [(255, 180, 180), (235, 25, 25), (150, 0, 0), (255, 70, 70)], (255, 85, 85), (175, 10, 10), (65, 0, 0), (245, 30, 30, 150), False, (255, 245, 245)),
    "49. Galaxy Cosmic Nebula": P("#6366F1", "metal", (240, 235, 255), (130, 100, 250), (30, 15, 85), [(65, 35, 145), (145, 65, 215), (35, 95, 195), (95, 45, 175)], (165, 115, 255), (80, 45, 175), (20, 10, 55), (135, 85, 250, 165), True, (235, 230, 255)),
    "50. Royal Indian Saffron Gold": P("#EA580C", "metal", (255, 250, 215), (255, 195, 25), (125, 65, 0), [(255, 215, 90), (255, 130, 15), (210, 65, 5), (255, 165, 35)], (255, 200, 45), (195, 105, 10), (75, 30, 0), (255, 145, 15, 150), True, (255, 245, 200)),
}


def fix_indic_unicode_matras(text):
    text=re.sub(r"([ਕ-ਹਖ਼-ਫ਼](?:੍[ਕ-ਹਖ਼-ਫ਼])?)"+chr(0x0a3f),lambda m:chr(0x0a3f)+m.group(1),text)
    text=re.sub(r"([क-हक़-य़](?:्[क-हक़-य़])?)"+chr(0x093f),lambda m:chr(0x093f)+m.group(1),text)
    return text

class Pro3DTextStudioX(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("3D Text Studio Pro X (V3.0) — Punjabi/Hindi + Edit Mode + AI Sparkles")
        self.geometry("1380x810")
        self.custom_tint_rgb = None
        self.preview_img_ref = None
        self.last_rendered_image = None
        self.fonts_dict = self.get_real_system_fonts()
        self.all_font_names = sorted(list(self.fonts_dict.keys()))
        self.preset_names = list(STUDIO_PRESETS.keys())

        self.grid_columnconfigure(0, weight=0)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=0)
        self.grid_rowconfigure(0, weight=1)

        # ================= LEFT PANEL: TEXT + EDIT MODE =================
        self.left_panel = ctk.CTkScrollableFrame(self, width=335, corner_radius=12, fg_color="#16181d")
        self.left_panel.grid(row=0, column=0, padx=(12, 6), pady=12, sticky="nsew")
        ctk.CTkLabel(self.left_panel, text="3D STUDIO PRO X (V3.0)", font=ctk.CTkFont(size=19, weight="bold"), text_color="#f8fafc").pack(pady=(8, 2))
        ctk.CTkLabel(self.left_panel, text="Punjabi/Hindi • Edit Mode • AI Sparkles", font=ctk.CTkFont(size=11), text_color="#38bdf8").pack(pady=(0, 10))

        # Text Inputs
        ctk.CTkLabel(self.left_panel, text="LINE 1 (ENGLISH / PUNJABI / HINDI)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#94a3b8").pack(anchor="w", padx=12)
        self.text1_input = ctk.CTkEntry(self.left_panel, height=34, font=ctk.CTkFont(size=13))
        self.text1_input.insert(0, "Golden")
        self.text1_input.pack(fill="x", padx=12, pady=(3, 6))
        self.style1_var = ctk.StringVar(value=self.preset_names[0])
        self.style1_menu = ctk.CTkOptionMenu(self.left_panel, values=self.preset_names, variable=self.style1_var, command=lambda _: self.render_preview())
        self.style1_menu.pack(fill="x", padx=12, pady=(0, 10))

        ctk.CTkLabel(self.left_panel, text="LINE 2 (SUB TEXT - OPTIONAL)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#94a3b8").pack(anchor="w", padx=12)
        self.text2_input = ctk.CTkEntry(self.left_panel, height=34, placeholder_text="Second line text...")
        self.text2_input.pack(fill="x", padx=12, pady=(3, 6))
        self.style2_var = ctk.StringVar(value=self.preset_names[1])
        self.style2_menu = ctk.CTkOptionMenu(self.left_panel, values=self.preset_names, variable=self.style2_var, command=lambda _: self.render_preview())
        self.style2_menu.pack(fill="x", padx=12, pady=(0, 10))

        # Font Search & Selector
        ctk.CTkLabel(self.left_panel, text="FONT SEARCH (ANMOL, ASEES, RAAVI, SCRIPT)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#94a3b8").pack(anchor="w", padx=12)
        self.font_search = ctk.CTkEntry(self.left_panel, placeholder_text="Type font name to search...")
        self.font_search.pack(fill="x", padx=12, pady=(3, 5))
        self.font_search.bind("<KeyRelease>", self.filter_fonts)

        default_font = next((f for f in self.all_font_names if "Brush" in f or "Script" in f or "Impact" in f), self.all_font_names[0])
        self.font_var = ctk.StringVar(value=default_font)
        self.font_menu = ctk.CTkOptionMenu(self.left_panel, values=self.all_font_names, variable=self.font_var, command=lambda _: self.render_preview())
        self.font_menu.pack(fill="x", padx=12, pady=(0, 10))

        # FULL EDIT MODE CONTROLS
        ctk.CTkLabel(self.left_panel, text="FULL EDIT MODE (ADJUSTMENTS)", font=ctk.CTkFont(size=11, weight="bold"), text_color="#fbbf24").pack(anchor="w", padx=12)
        ctk.CTkLabel(self.left_panel, text="Text Size:", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
        self.size_slider = ctk.CTkSlider(self.left_panel, from_=60, to=210, number_of_steps=30)
        self.size_slider.set(140)
        self.size_slider.pack(fill="x", padx=12, pady=(1, 5))

#         ctk.CTkLabel(self.left_panel, text="Letter Spacing (Tracking):", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
#         self.tracking_slider = ctk.CTkSlider(self.left_panel, from_=-10, to=45, number_of_steps=55)
#         self.tracking_slider.set(0)
#         self.tracking_slider.pack(fill="x", padx=12, pady=(1, 5))

        ctk.CTkLabel(self.left_panel, text="Line 1 & 2 Vertical Gap:", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
        self.linegap_slider = ctk.CTkSlider(self.left_panel, from_=-20, to=80, number_of_steps=50)
        self.linegap_slider.set(12)
        self.linegap_slider.pack(fill="x", padx=12, pady=(1, 5))

#         ctk.CTkLabel(self.left_panel, text="Text Slant / Tilt (Italic Angle):", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
#         self.slant_slider = ctk.CTkSlider(self.left_panel, from_=-25, to=25, number_of_steps=50)
#         self.slant_slider.set(0)
#         self.slant_slider.pack(fill="x", padx=12, pady=(1, 5))

        ctk.CTkLabel(self.left_panel, text="3D Extrusion Depth:", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
        self.depth_slider = ctk.CTkSlider(self.left_panel, from_=6, to=48, number_of_steps=42)
        self.depth_slider.set(22)
        self.depth_slider.pack(fill="x", padx=12, pady=(1, 5))

#         ctk.CTkLabel(self.left_panel, text="Bevel Sharpness & Height:", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
#         self.bevel_slider = ctk.CTkSlider(self.left_panel, from_=2, to=10, number_of_steps=16)
#         self.bevel_slider.set(5)
#         self.bevel_slider.pack(fill="x", padx=12, pady=(1, 5))

        ctk.CTkLabel(self.left_panel, text="AI Smart Star Sparkles (Count):", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
        self.sparkle_slider = ctk.CTkSlider(self.left_panel, from_=0, to=16, number_of_steps=16)
        self.sparkle_slider.set(8)
        self.sparkle_slider.pack(fill="x", padx=12, pady=(1, 5))

        ctk.CTkLabel(self.left_panel, text="Sparkle Flare Size:", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
        self.flaresize_slider = ctk.CTkSlider(self.left_panel, from_=20, to=70, number_of_steps=25)
        self.flaresize_slider.set(42)
        self.flaresize_slider.pack(fill="x", padx=12, pady=(1, 8))
        ctk.CTkLabel(self.left_panel, text="Text Glow Intensity:", font=ctk.CTkFont(size=11)).pack(anchor="w", padx=12)
        self.glow_slider = ctk.CTkSlider(self.left_panel, from_=0.0, to=2.5, number_of_steps=50)
        self.glow_slider.set(1.0)
        self.glow_slider.pack(fill="x", padx=12, pady=(1, 8))

        self.dir_var = ctk.StringVar(value="Down-Left (Classic PSD)")
        ctk.CTkOptionMenu(
            self.left_panel,
            values=["Down-Left (Classic PSD)", "Down-Right (3D Block)", "Straight Down (Heavy)"],
            variable=self.dir_var,
            command=lambda _: self.render_preview(),
        ).pack(fill="x", padx=12, pady=(2, 10))

        # Color Replacement
        ctk.CTkLabel(self.left_panel, text="COLOR REPLACEMENT & PRINT DPI", font=ctk.CTkFont(size=11, weight="bold"), text_color="#38bdf8").pack(anchor="w", padx=12)
        self.hue_slider = ctk.CTkSlider(self.left_panel, from_=0, to=360, number_of_steps=72)
        self.hue_slider.set(0)
        self.hue_slider.pack(fill="x", padx=12, pady=(3, 5))

        c_row = ctk.CTkFrame(self.left_panel, fg_color="transparent")
        c_row.pack(fill="x", padx=12, pady=(2, 8))
        ctk.CTkButton(c_row, text="Pick Color", width=140, height=28, fg_color="#2563eb", command=self.pick_custom_color).pack(side="left", padx=(0, 6))
        ctk.CTkButton(c_row, text="Reset", width=100, height=28, fg_color="#334155", command=self.reset_color).pack(side="left")

        self.quality_var = ctk.StringVar(value="3x Ultra-HD Print (300 DPI)")
        ctk.CTkOptionMenu(
            self.left_panel,
            values=["2x High-Res (300 DPI)", "3x Ultra-HD Print (300 DPI)", "4x Mega Flex Banner (300 DPI)"],
            variable=self.quality_var,
        ).pack(fill="x", padx=12, pady=(2, 12))

        # ================= CENTER PANEL: STUDIO CANVAS =================
        self.center_panel = ctk.CTkFrame(self, corner_radius=12, fg_color="#0f1115")
        self.center_panel.grid(row=0, column=1, padx=6, pady=12, sticky="nsew")
        self.center_panel.grid_rowconfigure(1, weight=1)
        self.center_panel.grid_columnconfigure(0, weight=1)

        self.toolbar = ctk.CTkFrame(self.center_panel, height=54, corner_radius=10, fg_color="#16181d")
        self.toolbar.grid(row=0, column=0, padx=12, pady=(12, 6), sticky="ew")
        ctk.CTkButton(self.toolbar, text="⚡ Apply & Render", height=36, font=ctk.CTkFont(size=13, weight="bold"), fg_color="#2563eb", hover_color="#1d4ed8", command=self.render_preview).pack(side="left", padx=8, pady=9)
        ctk.CTkButton(self.toolbar, text="💾 Export 300 DPI PNG", height=36, font=ctk.CTkFont(size=13, weight="bold"), fg_color="#16a34a", hover_color="#15803d", command=self.export_print_png).pack(side="right", padx=8, pady=9)
        ctk.CTkButton(self.toolbar, text="🔄 Update", width=90, height=36, font=ctk.CTkFont(size=12, weight="bold"), fg_color="#d97706", hover_color="#b45309", command=self.check_for_updates).pack(side="right", padx=4, pady=9)
        self.status_lbl = ctk.CTkLabel(self.toolbar, text="Ready • V3.0 Pro", font=ctk.CTkFont(size=12), text_color="#cbd5e1")
        self.status_lbl.pack(side="left", padx=10)

        self.preview_label = ctk.CTkLabel(self.center_panel, text="Rendering Studio Canvas...")
        self.preview_label.grid(row=1, column=0, padx=15, pady=15, sticky="nsew")

        # ================= RIGHT PANEL: 50 PRO STYLES =================
        self.right_container = ctk.CTkFrame(self, width=300, corner_radius=12, fg_color="#16181d")
        self.right_container.grid(row=0, column=2, padx=(6, 12), pady=12, sticky="nsew")
        self.right_container.grid_rowconfigure(2, weight=1)
        self.right_container.grid_columnconfigure(0, weight=1)

        ctk.CTkLabel(self.right_container, text="50 PRO 3D STYLES", font=ctk.CTkFont(size=15, weight="bold"), text_color="#f8fafc").grid(row=0, column=0, pady=(12, 4))
        self.preset_search = ctk.CTkEntry(self.right_container, placeholder_text="Search style (Glass, Neon, Wood)...")
        self.preset_search.grid(row=1, column=0, padx=12, pady=(0, 8), sticky="ew")
        self.preset_search.bind("<KeyRelease>", self.filter_presets)

        self.right_panel = ctk.CTkScrollableFrame(self.right_container, width=280, corner_radius=8, fg_color="#16181d")
        self.right_panel.grid(row=2, column=0, padx=4, pady=(0, 8), sticky="nsew")
        self.preset_cards = {}
        self.build_preset_gallery()
        self.render_preview()

    def check_for_updates(self):
        self.status_lbl.configure(text="Checking GitHub for updates...")
        self.update()
        try:
            req = urllib.request.Request(GITHUB_UPDATE_URL, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=8) as resp:
                new_code = resp.read().decode("utf-8")
            if "class Pro3DTextStudioX" in new_code:
                target_path = (
                    os.path.abspath(__file__)
                    if not getattr(sys, "frozen", False)
                    else os.path.join(os.path.dirname(sys.executable), "3d_text_studio_updated.py")
                )
                with open(target_path, "w", encoding="utf-8") as f:
                    f.write(new_code)
                messagebox.showinfo(
                    "Update Downloaded!",
                    f"Latest update save ho gaya hai:\n{target_path}\nRestart karke naya version chalayein!",
                )
            else:
                messagebox.showwarning("No Update", "GitHub link par valid update code nahi mila.")
        except Exception as e:
            messagebox.showerror("Update Failed", f"Pehle code me GITHUB_UPDATE_URL set karein ya internet check karein:\n{e}")
        self.status_lbl.configure(text="Ready • V3.0 Pro")

    def build_preset_gallery(self):
        for name, data in STUDIO_PRESETS.items():
            card = ctk.CTkFrame(self.right_panel, corner_radius=8, fg_color="#1e222b", height=40)
            card.pack(fill="x", padx=6, pady=3)
            swatch = ctk.CTkFrame(card, width=22, height=22, corner_radius=6, fg_color=data["tag"])
            swatch.pack(side="left", padx=(8, 8), pady=8)
            btn = ctk.CTkButton(
                card,
                text=name,
                anchor="w",
                height=30,
                fg_color="transparent",
                hover_color="#2d3340",
                font=ctk.CTkFont(size=12),
                command=lambda n=name: self.apply_preset(n),
            )
            btn.pack(side="left", fill="x", expand=True, padx=(0, 6))
            self.preset_cards[name] = card

    def filter_presets(self, event=None):
        q = self.preset_search.get().strip().lower()
        for name, card in self.preset_cards.items():
            if not q or q in name.lower():
                card.pack(fill="x", padx=6, pady=3)
            else:
                card.pack_forget()

    def apply_preset(self, name):
        self.style1_var.set(name)
        self.status_lbl.configure(text=f"Style: {name}")
        self.render_preview()

    def pick_custom_color(self):
        c = colorchooser.askcolor(title="Choose Replacement Color")
        if c and c[0]:
            self.custom_tint_rgb = tuple(int(x) for x in c[0])
            self.hue_slider.set(0)
            self.render_preview()

    def reset_color(self):
        self.custom_tint_rgb = None
        self.hue_slider.set(0)
        self.render_preview()

    def shift_rgb(self, rgb, hue_deg, target=None):
        r, g, b = rgb[0] / 255.0, rgb[1] / 255.0, rgb[2] / 255.0
        h, s, v = colorsys.rgb_to_hsv(r, g, b)
        if target is not None:
            th, ts, _ = colorsys.rgb_to_hsv(target[0] / 255.0, target[1] / 255.0, target[2] / 255.0)
            h, s = th, min(1.0, s * 0.4 + ts * 0.6)
        elif hue_deg > 0:
            h = (h + hue_deg / 360.0) % 1.0
        nr, ng, nb = colorsys.hsv_to_rgb(h, s, v)
        return (int(nr * 255), int(ng * 255), int(nb * 255))

    def get_palette(self, name):
        orig = STUDIO_PRESETS.get(name, STUDIO_PRESETS[self.preset_names[0]])
        hue_deg = self.hue_slider.get()
        target = self.custom_tint_rgb
        if hue_deg == 0 and target is None:
            return orig
        g_rgb = self.shift_rgb(orig["glow"][:3], hue_deg, target)
        return {
            "mode": orig.get("mode", "metal"),
            "bevel_hi": self.shift_rgb(orig["bevel_hi"], hue_deg, target),
            "bevel_mid": self.shift_rgb(orig["bevel_mid"], hue_deg, target),
            "bevel_lo": self.shift_rgb(orig["bevel_lo"], hue_deg, target),
            "fill": [self.shift_rgb(c, hue_deg, target) for c in orig["fill"]],
            "ext_light": self.shift_rgb(orig["ext_light"], hue_deg, target),
            "ext_mid": self.shift_rgb(orig["ext_mid"], hue_deg, target),
            "ext_dark": self.shift_rgb(orig["ext_dark"], hue_deg, target),
            "glow": (g_rgb[0], g_rgb[1], g_rgb[2], orig["glow"][3]),
            "glitter": orig["glitter"],
            "flare": self.shift_rgb(orig["flare"], hue_deg, target),
        }

    def filter_fonts(self, event=None):
        q = self.font_search.get().strip().lower()
        filt = self.all_font_names if not q else [f for f in self.all_font_names if q in f.lower()]
        if filt:
            self.font_menu.configure(values=filt)
            self.font_var.set(filt[0])

    def get_real_system_fonts(self):
        fonts = {}
        fdir = r"C:\Windows\Fonts"
        if os.path.exists(fdir):
            for fn in os.listdir(fdir):
                if fn.lower().endswith((".ttf", ".otf")):
                    path = os.path.join(fdir, fn)
                    try:
                        f = ImageFont.truetype(path, 20)
                        fam, st = f.getname()
                        dn = f"{fam} ({st})" if st != "Regular" else fam
                        if not any(x in dn.lower() for x in ["wingding", "webding", "symbol", "marlett", "holo"]):
                            fonts[dn] = path
                    except Exception:
                        continue
        return fonts or {"Default": None}

    def create_metallic_gradient(self, w, h, colors):
        base = np.zeros((h, w, 3), dtype=np.uint8)
        stops = np.linspace(0, h - 1, len(colors)).astype(int)
        for i in range(len(colors) - 1):
            y1, y2 = stops[i], stops[i + 1]
            c1, c2 = np.array(colors[i], dtype=np.float32), np.array(colors[i + 1], dtype=np.float32)
            for y in range(y1, y2 + 1):
                r = (y - y1) / max(1, y2 - y1)
                base[y, :] = (c1 * (1 - r) + c2 * r).astype(np.uint8)
        return Image.fromarray(base, "RGB")

    def add_glitter_texture(self, img, intensity=42):
        arr = np.array(img, dtype=np.int16)
        h, w, _ = arr.shape
        noise = np.random.normal(0, intensity, (h, w, 1))
        sp = (np.random.rand(h, w, 1) > 0.92) * 105
        arr[:, :, :3] = np.clip(arr[:, :, :3] + noise + sp, 0, 255)
        return Image.fromarray(arr.astype(np.uint8), "RGBA")

    def draw_pro_lens_flare(self, canvas, x, y, size=42, color=(255, 250, 220)):
        fl = Image.new("RGBA", canvas.size, (0, 0, 0, 0))
        dr = ImageDraw.Draw(fl)
        # Soft outer halo
        for r in range(max(2, size // 2), 1, -2):
            a = int(175 * (1 - r / max(1, size / 2)) ** 2.2)
            dr.ellipse([x - r, y - r, x + r, y + r], fill=(color[0], color[1], color[2], a))
        # Main horizontal & vertical 4-point star rays
        for i in range(-size, size + 1):
            a = int(255 * (1 - abs(i) / max(1, size)) ** 1.6)
            if 0 <= x + i < canvas.width and 0 <= y < canvas.height:
                fl.putpixel((x + i, y), (255, 255, 255, a))
            if 0 <= x < canvas.width and 0 <= y + i < canvas.height:
                fl.putpixel((x, y + i), (255, 255, 255, a))
        # Secondary diagonal 45-degree micro rays
        diag = int(size * 0.45)
        for i in range(-diag, diag + 1):
            a = int(160 * (1 - abs(i) / max(1, diag)) ** 1.8)
            if 0 <= x + i < canvas.width and 0 <= y + i < canvas.height:
                fl.putpixel((x + i, y + i), (color[0], color[1], color[2], a))
            if 0 <= x + i < canvas.width and 0 <= y - i < canvas.height:
                fl.putpixel((x + i, y - i), (color[0], color[1], color[2], a))
        return Image.alpha_composite(canvas, fl.filter(ImageFilter.GaussianBlur(0.7)))

    def find_ai_sparkle_peaks(self, mask, count, min_dist):
        if count<=0: return []
        sm=np.array(mask.filter(ImageFilter.GaussianBlur(2.5)),dtype=np.float32)/255.0
        gy,gx=np.gradient(sm);gxx=np.gradient(gx,axis=1);gyy=np.gradient(gy,axis=0);gxy=np.gradient(gx,axis=0)
        sc=np.abs(gxx*gyy-gxy*gxy)*(1.0+2.5*np.clip(-gx-gy,0,2.0))*((sm>0.25)&(sm<0.85))
        ys,xs=np.where(sc>0)
        if len(xs)==0: return []
        sel=[]
        for i in np.argsort(sc[ys,xs])[::-1]:
         cx,cy=int(xs[i]),int(ys[i])
         if all((cx-sx)**2+(cy-sy)**2>=min_dist**2 for sx,sy in sel):
          sel.append((cx,cy))
          if len(sel)>=count: break
        return sel
    def build_realistic_3d_bevel(self, mask, p, bevel_val, scale=1):
        W, H = mask.size
        m_arr = np.array(mask, dtype=np.float32) / 255.0
        mode = p.get("mode", "metal")
        blur_r = (bevel_val * (1.3 if mode == "emboss" else 0.9)) * scale
        h_arr = np.array(mask.filter(ImageFilter.GaussianBlur(blur_r)), dtype=np.float32) / 255.0
        gy, gx = np.gradient(h_arr)
        strength = (bevel_val * 1.1) if mode == "emboss" else (bevel_val * 0.9)
        light = np.clip((-gx * 0.75 - gy * 0.75) * (strength * scale), -1.0, 1.0)
        c_hi = np.array(p["bevel_hi"], dtype=np.float32)
        c_mid = np.array(p["bevel_mid"], dtype=np.float32)
        c_lo = np.array(p["bevel_lo"], dtype=np.float32)
        pos = np.expand_dims(np.clip(light, 0, 1), 2)
        neg = np.expand_dims(np.clip(-light, 0, 1), 2)
        neu = np.expand_dims(1.0 - np.abs(light), 2)
        rgb = c_mid * neu + c_hi * pos + c_lo * neg
        out = np.zeros((H, W, 4), dtype=np.uint8)
        out[:, :, :3] = np.clip(rgb, 0, 255).astype(np.uint8)
        out[:, :, 3] = (m_arr * (215 if mode == "glass" else 255)).astype(np.uint8)
        return Image.fromarray(out, "RGBA")

    def render_single_line(self, text, style_name, font_path, font_size, depth, sparkle_count, scale=1):
      text = fix_indic_unicode_matras(text)
      s_font = font_size * scale
      s_depth = depth * scale
      flare_base = int(self.flaresize_slider.get() * scale)
      try: font = ImageFont.truetype(font_path, s_font) if font_path else ImageFont.load_default()
      except Exception: font = ImageFont.load_default()
      dummy = Image.new("RGBA", (10, 10))
      x0, y0, x1, y1 = ImageDraw.Draw(dummy).textbbox((0, 0), text, font=font)
      tw, th = max(10, x1 - x0), max(10, y1 - y0)
      pad = 110 * scale
      W, H = tw + pad * 2, th + pad * 2
      canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
      p = self.get_palette(style_name)
      mode = p.get("mode", "metal")
      tx, ty = pad - x0, pad - y0
      shape_mask = Image.new("L", (W, H), 0)
      ImageDraw.Draw(shape_mask).text((tx, ty), text, font=font, fill=255)
      d = self.dir_var.get()
      dx, dy = (-0.65, 0.85) if "Down-Left" in d else ((0.65, 0.85) if "Down-Right" in d else (0.0, 1.0))
      sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
      sh.paste(Image.new("RGBA", (W, H), (0, 0, 0, 225)), (int(dx * (s_depth + 10 * scale)), int(dy * (s_depth + 12 * scale))), shape_mask)
      canvas = Image.alpha_composite(canvas, sh.filter(ImageFilter.GaussianBlur(15 * scale)))
      gl = Image.new("RGBA", (W, H), (0, 0, 0, 0))
      gl.paste(Image.new("RGBA", (W, H), (p["glow"][0], p["glow"][1], p["glow"][2], min(255, int(p["glow"][3] * self.glow_slider.get())))), (0, 0), shape_mask)
      canvas = Image.alpha_composite(canvas, gl.filter(ImageFilter.GaussianBlur((30 if mode == "neon" else 22) * scale)))
      ext = Image.new("RGBA", (W, H), (0, 0, 0, 0))
      c_l, c_m, c_d = np.array(p["ext_light"], dtype=np.float32), np.array(p["ext_mid"], dtype=np.float32), np.array(p["ext_dark"], dtype=np.float32)
      asheet = np.full((H, W, 1), 185 if mode == "glass" else 255, dtype=np.uint8)
      steps = max(14, int(s_depth * 1.4))
      for s in range(steps, 0, -1):
        t = s / steps
        wrgb = np.clip(c_l * 0.98, 0, 255) if s >= steps - 1 else c_m * (1.0 - 0.55 * t) + c_d * (0.55 * t)
        wrgb_3d = np.broadcast_to(wrgb, (H, W, 3)).astype(np.uint8)
        csheet = Image.fromarray(np.concatenate([wrgb_3d, asheet], axis=2), "RGBA")
        wimg = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        wimg.paste(csheet, (int(round(dx * s_depth * t)), int(round(dy * s_depth * t))), shape_mask)
        ext = Image.alpha_composite(ext, wimg)
      canvas = Image.alpha_composite(canvas, ext)
      canvas = Image.alpha_composite(canvas, self.build_realistic_3d_bevel(shape_mask, p, 4.5, scale=scale))
      inset = max(3 * scale, s_font // 34)
      ksize = int(inset * 2 + 1) | 1
      eroded = shape_mask.filter(ImageFilter.MinFilter(ksize))
      if mode != "neon":
        igr = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        igr.paste(Image.new("RGBA", (W, H), (20, 8, 0, 115 if mode == "glass" else 240)), (0, 0), eroded)
        canvas = Image.alpha_composite(canvas, igr)
      cmask = ImageChops.multiply(ImageChops.offset(eroded, 1 * scale, 1 * scale), eroded)
      ftex = self.create_metallic_gradient(W, H, p["fill"]).convert("RGBA")
      if p["glitter"]: ftex = self.add_glitter_texture(ftex, 45)
      if mode == "glass": ftex.putalpha(190)
      flayer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
      flayer.paste(ftex, (0, 0), cmask)
      canvas = Image.alpha_composite(canvas, flayer)
      if sparkle_count > 0:
        peaks = self.find_ai_sparkle_peaks(shape_mask, sparkle_count, max(45 * scale, s_font // 2))
        for idx_p, (px, py) in enumerate(peaks):
          canvas = self.draw_pro_lens_flare(canvas, px, py, size=int(flare_base * (1.15 if idx_p < 3 else 0.85)), color=p["flare"])
      crop_box = canvas.getbbox()
      return canvas.crop(crop_box) if crop_box else canvas

    def compose_artwork(self, scale=1):
        t1 = self.text1_input.get().strip() or "Golden"
        t2 = self.text2_input.get().strip()
        font_path = self.fonts_dict.get(self.font_var.get())
        base_size = int(self.size_slider.get())
        depth = int(self.depth_slider.get())
        sparkle_count = int(self.sparkle_slider.get())
        gap = int(self.linegap_slider.get() * scale)

        img1 = self.render_single_line(t1, self.style1_var.get(), font_path, base_size, depth, sparkle_count, scale=scale)
        if t2:
            img2 = self.render_single_line(t2, self.style2_var.get(), font_path, max(36, int(base_size * 0.58)), max(6, int(depth * 0.7)), max(0, sparkle_count // 2), scale=scale)
            W = max(img1.width, img2.width) + 60 * scale
            H = img1.height + img2.height + gap + 60 * scale
            out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
            out.paste(img1, ((W - img1.width) // 2, 30 * scale), img1)
            out.paste(img2, ((W - img2.width) // 2, 30 * scale + img1.height + gap), img2)
            return out
        return img1

    def render_preview(self):
        try:
            art = self.compose_artwork(scale=1)
            self.last_rendered_image = art

            # Dark studio backdrop for preview
            bg = Image.new("RGBA", (art.width + 80, art.height + 80), (15, 17, 21, 255))
            bg.paste(art, (40, 40), art)
            preview = bg.convert("RGB")

            max_w, max_h = 720, 620
            ratio = min(max_w / max(1, preview.width), max_h / max(1, preview.height), 1.0)
            new_size = (max(1, int(preview.width * ratio)), max(1, int(preview.height * ratio)))
            preview_resized = preview.resize(new_size, Image.Resampling.LANCZOS)

            ctk_img = ctk.CTkImage(light_image=preview_resized, dark_image=preview_resized, size=new_size)
            self.preview_img_ref = ctk_img
            self.preview_label.configure(image=ctk_img, text="")
            self.status_lbl.configure(text=f"Rendered {art.width}x{art.height}px • V3.0 Pro")
        except Exception as e:
            self.status_lbl.configure(text=f"Render Error: {e}")

    def export_print_png(self):
        q = self.quality_var.get()
        scale = 4 if "4x" in q else (3 if "3x" in q else 2)
        path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG Image", "*.png")],
            initialfile="3d_text_studio_300dpi.png",
        )
        if not path:
            return
        try:
            self.status_lbl.configure(text=f"Exporting {scale}x 300 DPI PNG...")
            self.update()
            art = self.compose_artwork(scale=scale)
            art.save(path, format="PNG", dpi=(300, 300))
            messagebox.showinfo("Export Complete", f"Saved 300 DPI PNG:\n{path}")
            self.status_lbl.configure(text="Exported 300 DPI PNG")
        except Exception as e:
            messagebox.showerror("Export Failed", str(e))


if __name__ == "__main__":
    app = Pro3DTextStudioX()
    app.mainloop()