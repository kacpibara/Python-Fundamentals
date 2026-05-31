import cv2
import os


def generate_meme(image_path, text):

    img = cv2.imread(image_path)

    bottom_border_height = 100
    bordered_img = cv2.copyMakeBorder(img, 0, bottom_border_height, 0, 0, cv2.BORDER_CONSTANT, value=[0, 0, 0])

    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = 1
    font_color = (255, 255, 255)
    font_thickness = 2
    text_size = cv2.getTextSize(text, font, font_scale, font_thickness)[0]
    text_x = (bordered_img.shape[1] - text_size[0]) // 2
    text_y = img.shape[0] + bottom_border_height - 20

    img_with_text = cv2.putText(bordered_img, text, (text_x, text_y), font, font_scale, font_color, font_thickness,
                                cv2.LINE_AA)

    cv2.imshow('Meme', img_with_text)
    cv2.waitKey(0)
    cv2.destroyAllWindows()

    cv2.imwrite('meme_result.png', img_with_text)

def main():
    images_dir = 'img'
    available_images = os.listdir(images_dir)

    print("Dostępne obrazki:")
    for index, image in enumerate(available_images):
        print(f"{index + 1}: {image}")

    choice = int(input("Wybierz numer obrazka: ")) - 1
    text = input("Wpisz tekst do wyświetlenia pod obrazkiem: ")

    if 0 <= choice < len(available_images):
        image_path = os.path.join(images_dir, available_images[choice])
        generate_meme(image_path, text)
    else:
        print("Niepoprawny wybór obrazka.")


if __name__ == '__main__':
    main()
