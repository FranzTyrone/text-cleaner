import re
import json
from typing import List, Dict, Any

class FusionBuilderConverter:
    def __init__(self):
        self.output = []
        
    def create_container(self, content: str, background_color: str = "", padding_top: str = "0px", padding_bottom: str = "0px") -> str:
        """Create a fusion builder container"""
        return f"""[fusion_builder_container hundred_percent="no" hundred_percent_height="no" hundred_percent_height_scroll="no" hundred_percent_height_center_content="yes" equal_height_columns="no" menu_anchor="" hide_on_mobile="small-visibility,medium-visibility,large-visibility" status="published" publish_date="" class="" id="" link_color="" link_hover_color="" border_sizes_top="" border_sizes_right="" border_sizes_bottom="" border_sizes_left="" border_color="" border_style="solid" margin_top_medium="" margin_bottom_medium="" margin_top_small="" margin_bottom_small="" margin_top="" margin_bottom="" padding_top_medium="" padding_right_medium="" padding_bottom_medium="" padding_left_medium="" padding_top_small="" padding_right_small="" padding_bottom_small="" padding_left_small="" padding_top="{padding_top}" padding_right="" padding_bottom="{padding_bottom}" padding_left="" background_type="single" background_image="" background_image_id="" background_position="left top" background_repeat="no-repeat" background_blend_mode="none" background_size="auto" background_color="{background_color}" gradient_start_color="" gradient_end_color="" gradient_start_position="0" gradient_end_position="100" gradient_type="linear" radial_direction="center center" linear_angle="180" lazy_load="avada-lazy" skip_lazy_load=""]
[fusion_builder_row]
[fusion_builder_column type="1_1" layout="1_1" align_self="auto" content_layout="column" align_content="flex-start" valign_content="flex-start" content_wrap="wrap" spacing="" center_content="no" link="" target="_self" min_height="" hide_on_mobile="small-visibility,medium-visibility,large-visibility" sticky_display="normal,sticky" class="" id="" type_medium="" type_small="" order_medium="0" order_small="0" dimension_spacing_medium="" dimension_spacing_small="" dimension_spacing="" dimension_margin_medium="" dimension_margin_small="" margin_top="" margin_bottom="" padding_medium="" padding_small="" padding_top="" padding_right="" padding_bottom="" padding_left="" hover_type="none" border_sizes="" border_color="" border_style="solid" border_radius="" box_shadow="no" dimension_box_shadow="" box_shadow_blur="0" box_shadow_spread="0" box_shadow_color="" box_shadow_style="" background_type="single" gradient_start_color="" gradient_end_color="" gradient_start_position="0" gradient_end_position="100" gradient_type="linear" radial_direction="center center" linear_angle="180" background_color="" background_image="" background_image_id="" background_position="left top" background_repeat="no-repeat" background_blend_mode="none" background_size="cover" background_parallax="none" enable_mobile="no" parallax_speed="0.3" background_video_mp4="" background_video_webm="" background_video_ogv="" background_video_preview_image="" background_video_preview_image_id="" overlay_color="" overlay_opacity="0.5" video_mute="yes" video_loop="yes" fade="no" border_position="all" animation_type="" animation_direction="left" animation_speed="0.3" animation_offset="" filter_type="regular" filter_hue="0" filter_saturation="100" filter_brightness="100" filter_contrast="100" filter_invert="0" filter_sepia="0" filter_opacity="100" filter_blur="0" filter_hue_hover="0" filter_saturation_hover="100" filter_brightness_hover="100" filter_contrast_hover="100" filter_invert_hover="0" filter_sepia_hover="0" filter_opacity_hover="100" filter_blur_hover="0"]
{content}
[/fusion_builder_column]
[/fusion_builder_row]
[/fusion_builder_container]"""

    def create_title(self, text: str, size: str = "2", color: str = "", alignment: str = "left") -> str:
        """Create a fusion title"""
        return f"""[fusion_title title_type="text" rotation_effect="bounceIn" display_time="1200" highlight_effect="circle" loop_animation="off" highlight_width="9" highlight_top_margin="0" before_text="" rotation_text="" highlight_text="" after_text="" content_align_medium="" content_align_small="" content_align="{alignment}" size="{size}" font_size="" animated_font_size="" fusion_font_family_title_font="" fusion_font_variant_title_font="" line_height="" letter_spacing="" text_shadow="no" text_shadow_vertical="" text_shadow_horizontal="" text_shadow_blur="0" text_shadow_color="" margin_top_medium="" margin_right_medium="" margin_bottom_medium="" margin_left_medium="" margin_top_small="" margin_right_small="" margin_bottom_small="" margin_left_small="" margin_top="" margin_right="" margin_bottom="" margin_left="" margin_top_mobile="" margin_bottom_mobile="" text_color="{color}" animated_text_color="" highlight_color="" style_type="default" sep_color="" link_color="" link_hover_color="" class="" id=""]{text}[/fusion_title]"""

    def create_text(self, text: str, color: str = "", alignment: str = "") -> str:
        """Create a fusion text block"""
        return f"""[fusion_text columns="" column_min_width="" column_spacing="" rule_style="default" rule_size="" rule_color="" content_alignment_medium="" content_alignment_small="" content_alignment="{alignment}" hide_on_mobile="small-visibility,medium-visibility,large-visibility" sticky_display="normal,sticky" class="" id="" margin_top="" margin_right="" margin_bottom="" margin_left="" font_size="" fusion_font_family_text_font="" fusion_font_variant_text_font="" line_height="" letter_spacing="" text_color="{color}" animation_type="" animation_direction="left" animation_speed="0.3" animation_offset=""]{text}[/fusion_text]"""

    def create_image(self, image_url: str, alt_text: str = "", alignment: str = "center", hover_effect: str = "none") -> str:
        """Create a fusion image frame"""
        return f"""[fusion_imageframe image_id="" max_width="" sticky_max_width="" style_type="none" blur="" stylecolor="" hover_type="{hover_effect}" bordersize="" bordercolor="" borderradius="" align_medium="none" align_small="none" align="{alignment}" margin_top="" margin_right="" margin_bottom="" margin_left="" lightbox="no" gallery_id="" lightbox_image="" lightbox_image_id="" alt="{alt_text}" link="" linktarget="_self" hide_on_mobile="small-visibility,medium-visibility,large-visibility" sticky_display="normal,sticky" class="" id="" animation_type="" animation_direction="left" animation_speed="0.3" animation_offset="" filter_hue="0" filter_saturation="100" filter_brightness="100" filter_contrast="100" filter_invert="0" filter_sepia="0" filter_opacity="100" filter_blur="0" filter_hue_hover="0" filter_saturation_hover="100" filter_brightness_hover="100" filter_contrast_hover="100" filter_invert_hover="0" filter_sepia_hover="0" filter_opacity_hover="100" filter_blur_hover="0" element_content=""]{image_url}[/fusion_imageframe]"""

    def create_button(self, text: str, link: str = "#", color: str = "default", size: str = "medium") -> str:
        """Create a fusion button"""
        return f"""[fusion_button link="{link}" text_transform="" title="" target="_self" link_attributes="" alignment_medium="" alignment_small="" alignment="" modal="" hide_on_mobile="small-visibility,medium-visibility,large-visibility" sticky_display="normal,sticky" class="" id="" color="{color}" button_gradient_top_color="" button_gradient_bottom_color="" button_gradient_top_color_hover="" button_gradient_bottom_color_hover="" accent_color="" accent_hover_color="" type="" bevel_color="" border_width="" border_radius="" border_color="" border_hover_color="" size="{size}" stretch="default" margin_top="" margin_right="" margin_bottom="" margin_left="" icon="" icon_position="left" icon_divider="no" animation_type="" animation_direction="left" animation_speed="0.3" animation_offset=""]{text}[/fusion_button]"""

    def create_separator(self, style: str = "single", color: str = "", width: str = "100%") -> str:
        """Create a fusion separator"""
        return f"""[fusion_separator style_type="{style}" hide_on_mobile="small-visibility,medium-visibility,large-visibility" sticky_display="normal,sticky" class="" id="" flex_grow="0" top_margin="" bottom_margin="" width="{width}" alignment="center" border_size="" color="{color}" icon="" icon_size="" icon_color="" icon_circle="" icon_circle_color=""]"""

    def parse_simple_text(self, content: str) -> str:
        """Parse simple text content and convert to Fusion Builder"""
        lines = content.strip().split('\n')
        fusion_content = []
        
        for line in lines:
            line = line.strip()
            if not line:
                continue
                
            # Check if it's a heading (starts with # or is in ALL CAPS and short)
            if line.startswith('#'):
                level = line.count('#')
                text = line.replace('#', '').strip()
                fusion_content.append(self.create_title(text, str(level)))
            elif line.isupper() and len(line) < 100:
                fusion_content.append(self.create_title(line, "2"))
            else:
                fusion_content.append(self.create_text(line))
        
        return self.create_container('\n'.join(fusion_content))

    def parse_structured_content(self, content_dict: Dict[str, Any]) -> str:
        """Parse structured content (JSON format)"""
        fusion_elements = []
        
        for item in content_dict.get('content', []):
            item_type = item.get('type', 'text')
            
            if item_type == 'heading':
                fusion_elements.append(
                    self.create_title(
                        item.get('text', ''),
                        item.get('level', '2'),
                        item.get('color', ''),
                        item.get('alignment', 'left')
                    )
                )
            elif item_type == 'text':
                fusion_elements.append(
                    self.create_text(
                        item.get('text', ''),
                        item.get('color', ''),
                        item.get('alignment', '')
                    )
                )
            elif item_type == 'image':
                fusion_elements.append(
                    self.create_image(
                        item.get('url', ''),
                        item.get('alt', ''),
                        item.get('alignment', 'center'),
                        item.get('hover_effect', 'none')
                    )
                )
            elif item_type == 'button':
                fusion_elements.append(
                    self.create_button(
                        item.get('text', 'Click Here'),
                        item.get('link', '#'),
                        item.get('color', 'default'),
                        item.get('size', 'medium')
                    )
                )
            elif item_type == 'separator':
                fusion_elements.append(
                    self.create_separator(
                        item.get('style', 'single'),
                        item.get('color', ''),
                        item.get('width', '100%')
                    )
                )
        
        return self.create_container('\n'.join(fusion_elements))

    def convert_content(self, content, content_type: str = "text") -> str:
        """Main conversion method"""
        if content_type == "text":
            return self.parse_simple_text(content)
        elif content_type == "json":
            if isinstance(content, str):
                content = json.loads(content)
            return self.parse_structured_content(content)
        else:
            return self.parse_simple_text(str(content))

# Example usage functions
def convert_simple_text(text_content: str) -> str:
    """Convert simple text to Fusion Builder format"""
    converter = FusionBuilderConverter()
    return converter.convert_content(text_content, "text")

def convert_json_content(json_content: str) -> str:
    """Convert JSON structured content to Fusion Builder format"""
    converter = FusionBuilderConverter()
    return converter.convert_content(json_content, "json")

# Example usage
if __name__ == "__main__":