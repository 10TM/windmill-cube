import zlib
import struct

def read_png(filename):
    with open(filename, 'rb') as f:
        data = f.read()
    assert data[:8] == b'\x89PNG\r\n\x1a\n', "Not a PNG"
    pos = 8
    idat = bytearray()
    width = 0
    height = 0
    color_type = 0
    bit_depth = 0
    while pos < len(data):
        length = struct.unpack('>I', data[pos:pos+4])[0]
        chunk_type = data[pos+4:pos+8]
        chunk_data = data[pos+8:pos+8+length]
        pos += 12 + length
        if chunk_type == b'IHDR':
            width, height, bit_depth, color_type, _, _, _ = struct.unpack('>IIBBBBB', chunk_data)
        elif chunk_type == b'IDAT':
            idat.extend(chunk_data)
        elif chunk_type == b'IEND':
            break

    raw = zlib.decompress(idat)
    bpp = 4 if color_type == 6 else 3
    stride = width * bpp + 1
    pixels = []
    
    # decode scanlines
    prev_row = bytearray(width * bpp)
    for y in range(height):
        filter_type = raw[y * stride]
        curr_row = bytearray(raw[y * stride + 1 : (y + 1) * stride])
        if filter_type == 0:
            pass
        elif filter_type == 1: # Sub
            for x in range(bpp, len(curr_row)):
                curr_row[x] = (curr_row[x] + curr_row[x - bpp]) & 0xFF
        elif filter_type == 2: # Up
            for x in range(len(curr_row)):
                curr_row[x] = (curr_row[x] + prev_row[x]) & 0xFF
        elif filter_type == 3: # Average
            for x in range(len(curr_row)):
                left = curr_row[x - bpp] if x >= bpp else 0
                up = prev_row[x]
                curr_row[x] = (curr_row[x] + ((left + up) >> 1)) & 0xFF
        elif filter_type == 4: # Paeth
            for x in range(len(curr_row)):
                left = curr_row[x - bpp] if x >= bpp else 0
                up = prev_row[x]
                upleft = prev_row[x - bpp] if x >= bpp else 0
                p = left + up - upleft
                pa = abs(p - left)
                pb = abs(p - up)
                pc = abs(p - upleft)
                if pa <= pb and pa <= pc:
                    pr = left
                elif pb <= pc:
                    pr = up
                else:
                    pr = upleft
                curr_row[x] = (curr_row[x] + pr) & 0xFF
        prev_row = curr_row
        row_pixels = []
        for x in range(0, len(curr_row), bpp):
            row_pixels.append((curr_row[x], curr_row[x+1], curr_row[x+2]))
        pixels.append(row_pixels)
    return width, height, pixels

def classify_color(r, g, b):
    # Colors: Yellow, White, Orange, Red, Green, Blue, Black (background/border)
    if r < 40 and g < 40 and b < 40:
        return 'BLACK'
    # Yellow: high R, high G, low B
    if r > 160 and g > 160 and b < 100:
        return 'YELLOW'
    # White: high R, high G, high B
    if r > 180 and g > 180 and b > 180:
        return 'WHITE'
    # Blue: low R, moderate/high G, high B
    if b > 140 and b > r + 30:
        return 'BLUE'
    # Green: low R, high G, low B
    if g > 120 and g > r + 20 and g > b + 20:
        return 'GREEN'
    # Red: high R, low G, low B
    if r > 150 and g < 70 and b < 70:
        return 'RED'
    # Orange: high R, moderate G (70..140), low B
    if r > 160 and 70 <= g <= 150 and b < 60:
        return 'ORANGE'
    return f'OTHER({r},{g},{b})'

w1, h1, px1 = read_png('/Users/luxn/.gemini/antigravity-ide/brain/10c5c5b0-68a3-41e3-8529-c9945de5dc62/.user_uploaded/media_1792666803477.png')
print(f"Image 1 size: {w1}x{h1}")

w2, h2, px2 = read_png('/Users/luxn/.gemini/antigravity-ide/brain/10c5c5b0-68a3-41e3-8529-c9945de5dc62/.user_uploaded/media_1792666816463.png')
print(f"Image 2 size: {w2}x{h2}")
