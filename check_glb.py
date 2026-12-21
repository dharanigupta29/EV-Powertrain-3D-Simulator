
import json
import struct
from pathlib import Path

model_path = Path("assets/electric_sedan.glb")

print("Checking 3D model...")
print("File exists:", model_path.exists())

if model_path.exists():
    data = model_path.read_bytes()

    print("File size:", round(len(data) / 1024, 2), "KB")
    print("GLB header:", data[:4])

    if data[:4] == b"glTF":
        chunk_length, chunk_type = struct.unpack(
            "<II", data[12:20]
        )

        gltf_data = json.loads(data[20:20 + chunk_length])

        print("Valid GLB file!")
        print("Meshes:", len(gltf_data.get("meshes", [])))
        print("Materials:", len(gltf_data.get("materials", [])))

        print("\nModel parts:")
        for node in gltf_data.get("nodes", [])[:50]:
            print("-", node.get("name", "Unnamed part"))

    else:
        print("ERROR: Not a valid GLB file.")

else:
    print("ERROR: Model not found.")
