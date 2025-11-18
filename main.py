import imageio
import numpy as np
from PIL import Image
import tensorflow as tf

# Define a simplified style transfer model (replace with a real one for better results)
def simple_style_transfer(content_image, style_image, alpha=0.5):
    """
    A very basic style transfer function.  For demonstration purposes only.
    Replace with a proper style transfer model (e.g., using TensorFlow Hub).
    """
    content_array = np.array(content_image)
    style_array = np.array(style_image)

    # Resize style image to content image size
    style_array = Image.fromarray(style_array).resize(content_array.shape[:2][::-1])
    style_array = np.array(style_array)

    # Simple average of content and style
    stylized_image = alpha * content_array + (1 - alpha) * style_array
    stylized_image = np.clip(stylized_image, 0, 255).astype(np.uint8)
    return Image.fromarray(stylized_image)

def create_synthetic_gif(output_path="synthetic_style_transfer.gif"):
    """
    Creates a synthetic GIF, applies style transfer, and saves the result.
    """
    # Create a synthetic GIF (replace with loading a real GIF)
    num_frames = 5
    width, height = 100, 100
    frames = []
    for i in range(num_frames):
        frame = np.zeros((height, width, 3), dtype=np.uint8)
        color = (i * 50) % 256  # Varying color
        frame[:, :, 0] = color
        frame[:, :, 1] = 255 - color
        frame[:, :, 2] = (color + 100) % 256
        frames.append(frame)

    # Define a synthetic style image (replace with loading a real style image)
    style_image = np.zeros((50, 50, 3), dtype=np.uint8)
    style_image[:, :, 0] = 255
    style_image[:, :, 1] = 0
    style_image[:, :, 2] = 255
    style_image = Image.fromarray(style_image)

    # Apply style transfer to each frame
    stylized_frames = []
    for frame in frames:
        content_image = Image.fromarray(frame)
        stylized_image = simple_style_transfer(content_image, style_image)
        stylized_frames.append(np.array(stylized_image))

    # Save the stylized frames as a GIF
    imageio.mimsave(output_path, stylized_frames, duration=0.2)  # 0.2 seconds per frame
    print(f"Stylized GIF saved to {output_path}")

if __name__ == "__main__":
    create_synthetic_gif()