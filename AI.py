import cv2
import mediapipe as mp
import winsound
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

#DETECTOR
base_options = python.BaseOptions(
    model_asset_path="hand_landmarker.task"
)

options = vision.HandLandmarkerOptions(
    base_options=base_options,
    num_hands=2
)

detector = vision.HandLandmarker.create_from_options(options)

gestur_sebelum = ""
jumlah_stabil = 0

#CAMERA
camera= cv2.VideoCapture(0)
while True:
     success, frame = camera.read()
     frame = cv2.flip(frame, 1)
     height, width, channel = frame.shape
     rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB) 
     mp_image = mp.Image(
        image_format=mp.ImageFormat.SRGB,
        data=rgb_frame
    )
     result = detector.detect(mp_image)

     if result.hand_landmarks:   

          #JARI JEMPOL
          landmark_3 = result.hand_landmarks[0][3]
          landmark_4 = result.hand_landmarks[0][4]

          if landmark_4.x > landmark_3.x:
               jempol_open = False
          else:
               jempol_open = True

          #JARI TELUNJUK
          landmark_7 = result.hand_landmarks[0][7]
          landmark_8 = result.hand_landmarks[0][8]

          if landmark_8.y > landmark_7.y:
               telunjuk_open = False
          else:
               telunjuk_open = True

          #JARI TENGAH
          landmark_11 = result.hand_landmarks[0][11]
          landmark_12 = result.hand_landmarks[0][12]

          if landmark_12.y > landmark_11.y:
               tengah_open = False
          else:
               tengah_open = True

          #JARI MANIS
          landmark_15 = result.hand_landmarks[0][15]
          landmark_16 = result.hand_landmarks[0][16]

          if landmark_16.y > landmark_15.y:
               manis_open = False
          else:
               manis_open = True

          #JARI KELINGKING
          landmark_19 = result.hand_landmarks[0][19]
          landmark_20 = result.hand_landmarks[0][20]

          if landmark_20.y > landmark_19.y:
               kelingking_open = False
          else:
               kelingking_open = True



          #BAGIAN KERANGKA TANGAN
          for landmark in result.hand_landmarks[0]:
               x = int(landmark.x * width)
               y = int(landmark.y * height)
        
               cv2.circle(frame, (x, y), 5, (255, 0, 0), -1)
        
          for connection in vision.HandLandmarksConnections.HAND_CONNECTIONS:
               start = connection.start
               end = connection.end
               landmark1 = result.hand_landmarks[0][start]
               landmark2 = result.hand_landmarks[0][end]

               x1 = int(landmark1.x * width)
               y1 = int(landmark1.y * height)
               x2 = int(landmark2.x * width)
               y2 = int(landmark2.y * height)
               cv2.line(frame, (x1,y1), (x2,y2), (0, 0, 255), 2)


          #GESTUR

          gestur = "No gestur"
          if not jempol_open and telunjuk_open and tengah_open and not manis_open and not kelingking_open:
               gestur = "peace"
          elif not jempol_open and not telunjuk_open and not tengah_open and not manis_open and not kelingking_open:
               gestur = "kepal"
          elif not jempol_open and telunjuk_open and not tengah_open and not manis_open and not kelingking_open:
               gestur = "telunjuk"

          if gestur == gestur_sebelum:
               jumlah_stabil += 1
          else:
               jumlah_stabil = 0
               gestur_sebelum = gestur

          if jumlah_stabil == 5:
               if gestur == "peace":
                    gambar = cv2.imread("karya.jpeg")
                    gambar = cv2.resize(gambar, (width // 2, height // 2))
                    cv2.imshow("gambar", gambar)
                    cv2.waitKey(2000)
                    cv2.destroyWindow("gambar")
                    
               elif gestur == "kepal":
                    winsound.PlaySound("hidup.wav", winsound.SND_FILENAME)
               elif gestur == "telunjuk":
                    gambar = cv2.imread("kelas.jpeg")
                    gambar = cv2.resize(gambar, (width // 2, height // 2))
                    cv2.imshow("gambar", gambar)
                    cv2.waitKey(2000)
                    cv2.destroyWindow("gambar")

          cv2.putText(frame, f"gestur ={gestur}", (20, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)








     else:
               cv2.putText(frame, "No hands detected", (20, 240), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)


     cv2.imshow("camera", frame)
     if cv2.waitKey(1) & 0xFF == ord("q"):
          break

     


camera.release()
cv2.destroyAllWindows()