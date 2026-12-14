"""
Forge Neo DOM selector map for critical components.

Provides explicit CSS selectors as fallback for components that cannot be 
resolved through either blocks.ui_loadsave.component_mapping or ui-config.json.

Paths are component paths without the trailing /value setting attribute.
Container IDs also let the frontend recover live Gradio components when the
backend only knows their ui-config aliases.
"""

FORGE_NEO_SELECTORS = {
    # txt2img generation settings
    "txt2img/Sampling steps":            "#txt2img_steps",
    "txt2img/CFG Scale":                 "#txt2img_cfg_scale",
    "txt2img/Sampling method":           "#txt2img_sampling",
    "txt2img/Schedule type":             "#txt2img_scheduler",

    # img2img generation settings
    "img2img/Denoising strength":        "#img2img_denoising_strength",
    "img2img/Sampling steps":            "#img2img_steps",
    "img2img/CFG Scale":                 "#img2img_cfg_scale",
    "img2img/Sampling method":           "#img2img_sampling",
    "img2img/Schedule type":             "#img2img_scheduler",

    # Forge's sampler script registers these independently of the direct paths.
    "customscript/sampler.py/txt2img/Sampling Method": "#txt2img_sampling",
    "customscript/sampler.py/txt2img/Sampling Steps":  "#txt2img_steps",
    "customscript/sampler.py/txt2img/Schedule Type":   "#txt2img_scheduler",
    "customscript/sampler.py/img2img/Sampling Method": "#img2img_sampling",
    "customscript/sampler.py/img2img/Sampling Steps":  "#img2img_steps",
    "customscript/sampler.py/img2img/Schedule Type":   "#img2img_scheduler",

    # Forge Neo 2.31 drops these from component_mapping via no_config(), and the label
    # fallback misses them on a localized UI (ko_KR shows "너비" for Width) -> size was never saved
    "txt2img/Width":                     "#txt2img_width",
    "txt2img/Height":                    "#txt2img_height",
    "txt2img/Distilled CFG Scale":       "#txt2img_distilled_cfg_scale",
    "txt2img/Hires steps":               "#txt2img_hires_steps",
    "txt2img/Hires CFG Scale":           "#txt2img_hr_cfg",
    "txt2img/Hires Distilled CFG Scale": "#txt2img_hr_distilled_cfg",
    "img2img/Width":                     "#img2img_width",
    "img2img/Height":                    "#img2img_height",
    "img2img/Distilled CFG Scale":       "#img2img_distilled_cfg_scale",
    # also no_config() in Forge Neo's Hires fix
    "txt2img/Resize width to":           "#txt2img_hr_resize_x",
    "txt2img/Resize height to":          "#txt2img_hr_resize_y",
    "txt2img/Hires sampling method":     "#hr_sampler",
    "txt2img/Hires schedule type":       "#hr_scheduler",
}


def add_selector_paths(component_ids, mapped_elem_ids):
    """Add the selector map's paths that neither component_mapping nor ui-config.json know.

    Forge Neo marks steps, CFG, sampler, scheduler, size and most Hires fix controls with
    no_config(): they are left out of component_mapping and never written to ui-config.json,
    so on an install whose ui-config.json has no older keys for them, State Manager never saw
    them. The frontend finds each control through its selector ("selector" source) and drops
    the path when the WebUI has no such control (reForge has no Distilled CFG, for one).

    Skips a control that is already mapped, by elem_id (reForge maps them all) or by a path
    that matches without regard to case, and adds one path per control: the sampler script's
    path first (the one older ui-config files and reForge use), so a saved config keeps one
    value per control. Returns the paths added, with the "/value" suffix.
    """
    known_paths = {str(key).lower() for key in component_ids}
    taken = {elem_id for elem_id in mapped_elem_ids if elem_id}
    for path, selector in FORGE_NEO_SELECTORS.items():
        if f"{path}/value".lower() in known_paths:
            taken.add(selector.lstrip("#"))
    added = []
    ordered = sorted(FORGE_NEO_SELECTORS.items(), key=lambda item: not item[0].startswith("customscript/"))
    for path, selector in ordered:
        elem_id = selector.lstrip("#")
        if elem_id in taken:
            continue
        key = f"{path}/value"
        component_ids[key] = {"id": None, "source": "selector"}
        known_paths.add(key.lower())
        taken.add(elem_id)
        added.append(key)
    return added
