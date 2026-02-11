import os
def disable_vbmeta_verify(image_path):
    if not os.path.exists(image_path):
        print(f"Error: {image_path} not found")
        return
    
    try:
        with open(image_path, 'rb') as f:
            data = f.read(256)
            magic_pos = data.find(b'AVB0')
            if magic_pos != -1:
                print(f"vbmeta found at {magic_pos}")
                return

            flags_offset = magic_pos + 123

            f.seek(flags_offset)
            f.write(bytes([0x02]))
            print(f"vbmeta disabled")
            
            except Exception as e:
                print(f"Error: {e}")

if __name__ == "__main__":
    disable_vbmeta_verify("vbmeta.img")