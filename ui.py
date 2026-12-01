"""
Professional HUD UI Rendering Engine.

Provides:
- Dark themed professional overlays
- Semi-transparent panels
- Status indicators
- Detection display
- Response display
- FPS counter
- Minimal but futuristic appearance
"""

from __future__ import annotations

import cv2
import numpy as np
from typing import Optional


# ============================================================================
# THEME COLORS (Modern Dark)
# ============================================================================

COLOR_BG_DARK = (20, 24, 30)        # Main background
COLOR_BG_DARKER = (15, 18, 23)      # Darker accents
COLOR_PANEL_BG = (25, 30, 40)       # Panel background
COLOR_TEXT_PRIMARY = (255, 255, 255) # Main text (white)
COLOR_TEXT_SECONDARY = (180, 220, 255) # Secondary text (cyan-ish)
COLOR_TEXT_MUTED = (100, 120, 150)  # Muted text
COLOR_ACCENT_CYAN = (110, 230, 255)  # Cyan accent
COLOR_ACCENT_GREEN = (60, 220, 130)  # Green accent (success)
COLOR_ACCENT_ORANGE = (25, 160, 255) # Orange accent (warning)
COLOR_ACCENT_RED = (50, 50, 200)     # Red accent (error)

# Status colors
STATUS_COLORS = {
    "idle": COLOR_TEXT_MUTED,
    "listening": COLOR_ACCENT_CYAN,
    "processing": COLOR_ACCENT_ORANGE,
    "detecting": COLOR_ACCENT_GREEN,
    "error": COLOR_ACCENT_RED,
}


# ============================================================================
# UI HELPER FUNCTIONS
# ============================================================================

def draw_semi_transparent_bg(
    frame: np.ndarray,
    x1: int,
    y1: int,
    x2: int,
    y2: int,
    color: tuple[int, int, int] = COLOR_PANEL_BG,
    alpha: float = 0.7,
) -> np.ndarray:
    """Draw semi-transparent rectangle on frame."""
    overlay = frame.copy()
    cv2.rectangle(overlay, (x1, y1), (x2, y2), color, -1)
    return cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0)


def put_text_shadowed(
    frame: np.ndarray,
    text: str,
    position: tuple[int, int],
    font_scale: float = 0.6,
    thickness: int = 1,
    color: tuple[int, int, int] = COLOR_TEXT_PRIMARY,
    font: int = cv2.FONT_HERSHEY_SIMPLEX,
) -> np.ndarray:
    """Put text with subtle shadow for better readability."""
    x, y = position
    # Shadow
    cv2.putText(
        frame, text, (x + 1, y + 1),
        font, font_scale, (0, 0, 0), thickness + 1,
        cv2.LINE_AA
    )
    # Main text
    cv2.putText(
        frame, text, position,
        font, font_scale, color, thickness,
        cv2.LINE_AA
    )
    return frame


# ============================================================================
# HUD RENDERER CLASS
# ============================================================================

class HUDRenderer:
    """
    Renders professional HUD overlays on video frames.
    
    Components:
    - Top panel: FPS, timestamp, status
    - Left panel: Current detections
    - Right panel: Recently detected objects
    - Bottom panel: Assistant response
    - Center: Bounding boxes and labels
    """

    def __init__(self, frame_width: int = 1280, frame_height: int = 720):
        """
        Initialize HUD renderer.
        
        Args:
            frame_width: Frame width in pixels
            frame_height: Frame height in pixels
        """
        self.width = frame_width
        self.height = frame_height
        self.panel_height = 100  # Top/bottom panels
        self.panel_width = 250   # Left/right panels

    def draw_top_panel(
        self,
        frame: np.ndarray,
        fps: float,
        status: str = "idle",
        additional_text: str = "",
    ) -> np.ndarray:
        """
        Draw top panel with FPS, status, and metadata.
        
        Args:
            frame: Input frame
            fps: Current FPS
            status: Status indicator (idle, listening, processing, detecting)
            additional_text: Optional additional text
        """
        # Semi-transparent bg
        frame = draw_semi_transparent_bg(
            frame, 0, 0, self.width, self.panel_height,
            COLOR_PANEL_BG, alpha=0.8
        )
        
        # Top border
        cv2.line(frame, (0, self.panel_height), (self.width, self.panel_height),
                COLOR_ACCENT_CYAN, 1)
        
        # FPS (left)
        fps_text = f"FPS: {fps:.1f}"
        put_text_shadowed(frame, fps_text, (15, 30),
                         font_scale=0.7, color=COLOR_TEXT_SECONDARY)
        
        # Status indicator (center)
        status_color = STATUS_COLORS.get(status, COLOR_TEXT_MUTED)
        status_text = f"● {status.upper()}"
        put_text_shadowed(frame, status_text, (self.width // 2 - 50, 30),
                         font_scale=0.7, color=status_color)
        
        # Additional text (right)
        if additional_text:
            put_text_shadowed(frame, additional_text,
                            (self.width - 200, 30),
                            font_scale=0.6, color=COLOR_TEXT_SECONDARY)
        
        # Smaller subtitle
        subtitle = "AI Vision Assistant | Real-time Detection"
        put_text_shadowed(frame, subtitle, (15, 65),
                         font_scale=0.5, color=COLOR_TEXT_MUTED)
        
        return frame

    def draw_left_panel(
        self,
        frame: np.ndarray,
        detections_summary: dict,
        max_items: int = 8,
    ) -> np.ndarray:
        """
        Draw left panel with current detections.
        
        Args:
            frame: Input frame
            detections_summary: {object: {count, confidence_avg, positions}}
            max_items: Maximum items to display
        """
        panel_y_start = self.panel_height
        panel_y_end = self.height - self.panel_height
        
        # Semi-transparent bg
        frame = draw_semi_transparent_bg(
            frame, 0, panel_y_start, self.panel_width, panel_y_end,
            COLOR_PANEL_BG, alpha=0.85
        )
        
        # Panel border
        cv2.line(frame, (self.panel_width, panel_y_start),
                (self.panel_width, panel_y_end),
                COLOR_ACCENT_CYAN, 1)
        
        # Title
        put_text_shadowed(frame, "DETECTED", (12, panel_y_start + 25),
                         font_scale=0.65, color=COLOR_ACCENT_CYAN, thickness=2)
        
        # Detection items
        y_offset = panel_y_start + 55
        item_height = 35
        items_shown = 0
        
        for obj_name, data in list(detections_summary.items())[:max_items]:
            if items_shown >= max_items:
                break
            
            count = data["count"]
            conf = data["confidence_avg"]
            
            # Item background
            item_y1 = y_offset
            item_y2 = y_offset + item_height - 5
            
            frame = draw_semi_transparent_bg(
                frame, 5, item_y1, self.panel_width - 10, item_y2,
                COLOR_BG_DARKER, alpha=0.5
            )
            
            # Object name and count
            label_text = f"{obj_name.title()}"
            put_text_shadowed(frame, label_text, (12, item_y1 + 15),
                            font_scale=0.6, color=COLOR_TEXT_PRIMARY)
            
            # Count and confidence
            info_text = f"x{count} | {conf:.0%}"
            put_text_shadowed(frame, info_text, (12, item_y1 + 28),
                            font_scale=0.5, color=COLOR_TEXT_SECONDARY)
            
            y_offset += item_height
            items_shown += 1
        
        if not detections_summary:
            put_text_shadowed(frame, "No detections", (12, y_offset + 15),
                            font_scale=0.55, color=COLOR_TEXT_MUTED)
        
        return frame

    def draw_right_panel(
        self,
        frame: np.ndarray,
        recent_objects: list[str],
        max_items: int = 8,
    ) -> np.ndarray:
        """
        Draw right panel with recently detected objects.
        
        Args:
            frame: Input frame
            recent_objects: List of recently detected object names
            max_items: Maximum items to display
        """
        panel_x_start = self.width - self.panel_width
        panel_y_start = self.panel_height
        panel_y_end = self.height - self.panel_height
        
        # Semi-transparent bg
        frame = draw_semi_transparent_bg(
            frame, panel_x_start, panel_y_start,
            self.width, panel_y_end,
            COLOR_PANEL_BG, alpha=0.85
        )
        
        # Panel border
        cv2.line(frame, (panel_x_start, panel_y_start),
                (panel_x_start, panel_y_end),
                COLOR_ACCENT_GREEN, 1)
        
        # Title
        put_text_shadowed(frame, "RECENTLY SEEN", (panel_x_start + 12, panel_y_start + 25),
                         font_scale=0.6, color=COLOR_ACCENT_GREEN, thickness=2)
        
        # Recently seen items
        y_offset = panel_y_start + 55
        
        # Deduplicate while maintaining order
        unique_recent = []
        seen = set()
        for obj in recent_objects:
            if obj not in seen:
                unique_recent.append(obj)
                seen.add(obj)
                if len(unique_recent) >= max_items:
                    break
        
        for idx, obj_name in enumerate(unique_recent):
            if idx >= max_items:
                break
            
            text = f"• {obj_name.title()}"
            color_fade = int(200 - (idx * 15))  # Fade effect
            color_fade = max(100, color_fade)
            text_color = (color_fade, color_fade + 50, 255)
            
            put_text_shadowed(frame, text,
                            (panel_x_start + 15, y_offset),
                            font_scale=0.58, color=text_color)
            y_offset += 28
        
        if not recent_objects:
            put_text_shadowed(frame, "None yet", (panel_x_start + 15, y_offset),
                            font_scale=0.55, color=COLOR_TEXT_MUTED)
        
        return frame

    def draw_bottom_panel(
        self,
        frame: np.ndarray,
        response_text: str = "",
        current_query: str = "",
    ) -> np.ndarray:
        """
        Draw bottom panel with assistant response and query.
        
        Args:
            frame: Input frame
            response_text: Assistant response to display
            current_query: Current query being processed
        """
        panel_y_start = self.height - self.panel_height
        
        # Semi-transparent bg
        frame = draw_semi_transparent_bg(
            frame, 0, panel_y_start, self.width, self.height,
            COLOR_PANEL_BG, alpha=0.85
        )
        
        # Top border
        cv2.line(frame, (0, panel_y_start), (self.width, panel_y_start),
                COLOR_ACCENT_ORANGE, 1)
        
        # Title
        put_text_shadowed(frame, "ASSISTANT", (15, panel_y_start + 22),
                         font_scale=0.65, color=COLOR_ACCENT_ORANGE, thickness=2)
        
        # Response text (with wrapping)
        if response_text:
            max_width = self.width - 40
            words = response_text.split()
            lines = []
            current_line = ""
            
            for word in words:
                test_line = current_line + " " + word if current_line else word
                test_size = cv2.getTextSize(test_line, cv2.FONT_HERSHEY_SIMPLEX,
                                           0.55, 1)[0]
                if test_size[0] < max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            
            if current_line:
                lines.append(current_line)
            
            # Draw response lines
            y_pos = panel_y_start + 50
            for line in lines[:2]:  # Max 2 lines
                put_text_shadowed(frame, line, (20, y_pos),
                                font_scale=0.55, color=COLOR_TEXT_PRIMARY)
                y_pos += 25
        else:
            put_text_shadowed(frame, "Waiting for query...", (20, panel_y_start + 50),
                            font_scale=0.55, color=COLOR_TEXT_MUTED)
        
        return frame

    def draw_bounding_boxes(
        self,
        frame: np.ndarray,
        detections: list,  # List of Detection objects
        thickness: int = 2,
        with_labels: bool = True,
    ) -> np.ndarray:
        """
        Draw bounding boxes with labels on frame.
        
        Args:
            frame: Input frame
            detections: List of Detection objects
            thickness: Box thickness
            with_labels: Whether to draw labels
        """
        for detection in detections:
            x1, y1, x2, y2 = detection.box
            
            # Color based on confidence
            conf = detection.confidence
            if conf > 0.8:
                color = COLOR_ACCENT_GREEN
            elif conf > 0.6:
                color = COLOR_ACCENT_ORANGE
            else:
                color = COLOR_ACCENT_RED
            
            # Draw box
            cv2.rectangle(frame, (x1, y1), (x2, y2), color, thickness, cv2.LINE_AA)
            
            # Draw label if requested
            if with_labels:
                label = f"{detection.label} {conf:.2f}"
                font_scale = 0.55
                thickness_text = 1
                
                text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX,
                                           font_scale, thickness_text)[0]
                text_width, text_height = text_size
                
                # Label background
                label_y1 = max(y1 - text_height - 10, 0)
                label_y2 = max(y1, text_height + 10)
                
                frame = draw_semi_transparent_bg(
                    frame, x1, label_y1, x1 + text_width + 12, label_y2,
                    color, alpha=0.7
                )
                
                # Label text
                put_text_shadowed(frame, label, (x1 + 6, label_y2 - 4),
                                font_scale=font_scale, thickness=thickness_text,
                                color=(255, 255, 255))
        
        return frame

    def render(
        self,
        frame: np.ndarray,
        fps: float,
        detections: list,
        detections_summary: dict,
        recent_objects: list[str],
        response_text: str = "",
        status: str = "idle",
    ) -> np.ndarray:
        """
        Render complete HUD on frame.
        
        Args:
            frame: Input frame
            fps: Current FPS
            detections: List of Detection objects
            detections_summary: Detection summary dict
            recent_objects: List of recently seen objects
            response_text: Assistant response text
            status: Current status
            
        Returns:
            Frame with HUD rendered
        """
        output = frame.copy()
        
        # Draw all panels
        output = self.draw_top_panel(output, fps, status)
        output = self.draw_left_panel(output, detections_summary)
        output = self.draw_right_panel(output, recent_objects)
        output = self.draw_bottom_panel(output, response_text)
        
        # Draw bounding boxes
        output = self.draw_bounding_boxes(output, detections)
        
        return output


__all__ = [
    "HUDRenderer",
    "draw_semi_transparent_bg",
    "put_text_shadowed",
    "STATUS_COLORS",
    # Colors
    "COLOR_BG_DARK",
    "COLOR_TEXT_PRIMARY",
    "COLOR_ACCENT_CYAN",
    "COLOR_ACCENT_GREEN",
    "COLOR_ACCENT_ORANGE",
]
