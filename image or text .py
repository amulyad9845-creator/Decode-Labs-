import cv2
import numpy as np
import pytesseract
from pytesseract import Output

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

img = np.ones((200, 500, 3), dtype=np.uint8) * 255
cv2.putText(img, "INVOICE #0042", (30, 70), cv2.FONT_HERSHEY_SIMPLEX, 1.0, (0, 0, 0), 2)
cv2.putText(img, "TOTAL: $499.00", (30, 130), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 0), 2)

gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
blur = cv2.GaussianBlur(gray, (5, 5), 0)
_, thresh = cv2.threshold(blur, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

cv2.imwrite("thresh_output.png", thresh)

data = pytesseract.image_to_data(thresh, config='--psm 3', output_type=Output.DICT)

extracted_words = []

for i in range(len(data['text'])):
    conf = int(data['conf'][i])
    text = data['text'][i].strip()
    
    if conf >= 80 and text:
        extracted_words.append(text)
        
        x, y, w, h = data['left'][i], data['top'][i], data['width'][i], data['height'][i]
        
        cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)
        cv2.putText(img, f"{text} ({conf}%)", (x, y - 5), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.4, (255, 0, 0), 1)

cv2.imwrite("ocr_result.png", img)

print("==================================================")
print("      DECODELABS PROJECT 4: OCR PIPELINE          ")
print("==================================================")
print("Recognized Text (>= 80% Conf):")
print(" -> " + " ".join(extracted_words))
print("--------------------------------------------------")
print("[+] Visual validation saved as: 'ocr_result.png'")
print("==================================================")