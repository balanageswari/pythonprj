import qrcode
import cv2

print("====== QR Code Generator & Scanner ======")
print("1. Generate QR Code")
print("2. Scan QR Code")

choice = input("Enter choice: ")

# Generate QR
if choice == "1":
    text = input("Enter text or URL: ")

    img = qrcode.make(text)
    img.save("my_qr.png")

    print("QR generated successfully")
    print("Saved as my_qr.png")


# Scan QR using webcam (without pyzbar)
elif choice == "2":

    detector = cv2.QRCodeDetector()

    cap = cv2.VideoCapture(0)

    print("Camera opened...")
    print("Show QR code")
    print("Press Q to exit")

    while True:

        success, frame = cap.read()

        data, bbox, _ = detector.detectAndDecode(frame)

        if data:
            print("Detected:", data)

            if bbox is not None:
                for i in range(len(bbox[0])):
                    pt1 = tuple(bbox[0][i].astype(int))
                    pt2 = tuple(
                        bbox[0][(i+1) % len(bbox[0])].astype(int)
                    )

                    cv2.line(frame, pt1, pt2, (255,0,0), 2)

        cv2.imshow("QR Scanner", frame)

        if cv2.waitKey(1) == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

else:
    print("Invalid choice")
