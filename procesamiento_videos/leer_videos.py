import cv2 as cv


def reescalado(frame, scale=0.50):
    width = int(frame.shape[1] * scale)
    height = int(frame.shape[0] * scale)
    dimensions = (width, height)

    return cv.resize(frame, dimensions, interpolation=cv.INTER_AREA)

capture = cv.VideoCapture('C:/Users/gokuf/Videos/videos/perro.mp4')  

while True:
    isTrue, frame = capture.read()
    
    if not isTrue:
        break
        
    frame_resized = reescalado(frame, scale=.2)

    cv.imshow('perro', frame)

    if cv.waitKey(20) & 0xFF == ord('d'):
        break


capture.release()
cv.destroyAllWindows()