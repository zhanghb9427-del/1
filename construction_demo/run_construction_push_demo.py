from __future__ import annotations

import json
import traceback
from datetime import datetime, timezone
from pathlib import Path

import imageio.v2 as imageio
import numpy as np
from PIL import Image, ImageDraw


def annotate_frame(frame: np.ndarray, step: int, text: str) -> np.ndarray:
    img = Image.fromarray(frame)
    draw = ImageDraw.Draw(img)
    draw.rectangle((0, 0, img.width, 26), fill=(0, 0, 0))
    draw.text((6, 6), f"ConstructionPush | step={step} | {text}", fill=(255, 255, 0))
    return np.array(img)


def ensure_rgb(frame: np.ndarray) -> np.ndarray:
    if isinstance(frame, (tuple, list)):
        frame = frame[0]
    if frame.ndim == 2:
        frame = np.stack([frame, frame, frame], axis=-1)
    if frame.shape[-1] == 4:
        frame = frame[..., :3]
    return frame.astype(np.uint8)


def main() -> None:
    out_dir = Path("construction_demo") / "outputs"
    out_dir.mkdir(parents=True, exist_ok=True)

    log_path = out_dir / "run_log.txt"
    config_path = out_dir / "demo_config.json"

    logs: list[str] = []

    def log(msg: str) -> None:
        timestamp = datetime.now(timezone.utc).isoformat()
        line = f"[{timestamp}] {msg}"
        print(line)
        logs.append(line)

    config = {
        "demo_name": "ConstructionPush",
        "env_id": "swm/PushT-v1",
        "num_steps": 80,
        "seed": 7,
        "policy": "random",
        "construction_story": "A small loader pushes a concrete barrier into an installation zone.",
        "fallback_used": False,
        "fallback_reason": "",
    }

    frames: list[np.ndarray] = []
    log("Starting ConstructionPush demo.")

    try:
        import stable_worldmodel as swm

        world = swm.World(config["env_id"], num_envs=1, image_shape=(96, 96), max_episode_steps=config["num_steps"], verbose=0)
        env = world.envs
        env.reset(seed=config["seed"])
        log("Created swm.World and reset environment.")

        first = ensure_rgb(env.render())
        frames.append(annotate_frame(first, 0, "initial site layout"))

        action_space = world.single_action_space
        for step in range(1, config["num_steps"] + 1):
            action = action_space.sample()
            _, _, terminated, truncated, _ = env.step(np.array([action]))
            frame = ensure_rgb(env.render())
            frames.append(annotate_frame(frame, step, "pushing barrier"))
            if np.any(terminated) or np.any(truncated):
                log(f"Episode ended early at step={step}.")
                break

        world.close()
        log(f"Collected {len(frames)} frames from {config['env_id']}.")

    except Exception as exc:
        config["fallback_used"] = True
        config["fallback_reason"] = str(exc)
        log(f"SWM environment failed: {exc}")
        log(traceback.format_exc())
        log("Falling back to synthetic 2D construction push animation.")

        h, w = 256, 256
        block_xy = [40.0, 120.0]
        for step in range(config["num_steps"] + 1):
            canvas = np.zeros((h, w, 3), dtype=np.uint8)
            canvas[:, :] = (70, 70, 70)
            canvas[100:160, 180:240] = (0, 180, 0)
            bx, by = int(block_xy[0]), int(block_xy[1])
            canvas[by:by + 30, bx:bx + 45] = (140, 140, 140)
            loader_x = max(0, bx - 20)
            canvas[by + 5:by + 25, loader_x:loader_x + 16] = (255, 165, 0)
            frames.append(annotate_frame(canvas, step, "fallback animation"))
            block_xy[0] += 2.0

    if not frames:
        raise RuntimeError("No frames generated.")

    idx_mid = len(frames) // 2
    output_files = {
        "run_log": str(log_path),
        "config": str(config_path),
        "initial": str(out_dir / "initial_state.png"),
        "intermediate": str(out_dir / "intermediate_state.png"),
        "final": str(out_dir / "final_state.png"),
        "gif": str(out_dir / "construction_push_demo.gif"),
    }

    imageio.imwrite(output_files["initial"], frames[0])
    imageio.imwrite(output_files["intermediate"], frames[idx_mid])
    imageio.imwrite(output_files["final"], frames[-1])
    imageio.mimsave(output_files["gif"], frames, duration=0.08)

    config["frames_generated"] = len(frames)
    config["output_files"] = output_files
    config_path.write_text(json.dumps(config, indent=2), encoding="utf-8")
    log(f"Saved outputs to: {out_dir.resolve()}")

    log_path.write_text("\n".join(logs) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
