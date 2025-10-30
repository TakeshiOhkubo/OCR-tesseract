import os
from PIL import Image
import pyocr
import pyocr.builders
from glob import glob


#-----------------
def Tesseract_OCR(img_org):
    # adding the Tesseract directory to PATH
    tess_path1="C:/Program Files/Tesseract-OCR"
    if tess_path1 not in os.environ["PATH"].split(os.pathsep):
        os.environ["PATH"] += os.pathsep+tess_path1

    # acquisition of OCR engine
    tools=pyocr.get_available_tools()
    tool=tools[0]

    # OCR execution
    #builder=pyocr.builders.TextBuilder()    # default=3
    #result1=tool.image_to_string(img_org, lang="jpn+jpn_vert+eng+greek", builder=builder)
    result1=tool.image_to_string(img_org, lang="jpn+jpn_vert+greek", builder=pyocr.builders.TextBuilder(tesseract_layout=1))

    return result1
#-----------------


files1=glob('folder/**/*.png', recursive=True)
files2=glob('folder/**/*.jpg', recursive=True)
files3=glob('folder/**/*.jpeg', recursive=True)
files4=glob('folder/image_file/**/*.jpg', recursive=True)
#files1 +=files2+files3
files1=files4
text2=''


for file in files1:
    img_org=Image.open(file)
    result1=Tesseract_OCR(img_org)
    print(file)
    print(result1)
    text2 +=file+'\n'+result1+'\n\n'

# save text
with open('folder/OCR_out1.txt', mode='w', encoding='UTF8') as file2:
    file2.write(text2)


print(files1)
print('file count=', len(files1))


# in command line
# Tesseract -psm 6

# PSM(page segmentation mode), default=3
#    0　テキストの傾斜角度や言語の種類を検知（OSD）して出力
#    1　OSDありでOCR（回転した画像にも対応してOCR可）
#    2　OSDなしでテキストの傾斜角度情報を標準出力（OCRなし）
#    3　OSDなしでOCR（デフォルトの設定はこれ）
#    4　単一列にさまざまなテキストサイズが入り混じったものと想定してOCR
#    5　縦書きのまとまった文章と想定してOCR
#    6　横書きのまとまった文章と想定してOCR
#    7　一行の文章と想定してOCR
#    8　一単語と想定してOCR
#    9　円の中に一単語がある想定でOCR（①、②など）
#    10　一文字と想定してOCR
#    11　順序を気にせずできるだけ画像内に含まれる文章をOCRで取得
#    12　OSDありでできるだけ画像内に含まれる文章をOCRで取得
#    13　Tesseract固有の処理を飛ばして一行の文章としてOCR処理
