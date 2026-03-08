import glob
import xml.etree.ElementTree as ET
import subprocess

ET.register_namespace("", "http://www.w3.org/2000/svg")

lilypondVersion = '\\version "2.24.4"'
lilypondLocation = 'c:\\Users\\dgbro\\lilypond-2.24.4\\bin\\lilypond'
filename = 'minimal-file'
temporaryFilesLocation = 'intermediate\\'
blankSVGFile = 'blank-page.svg'

flashcardCount = 0
with open('flashcards.txt', 'r') as flashcards:
    for line in flashcards:
        flashcardCount += 1
        flashcardSides = line.split(':')
        with open(temporaryFilesLocation + str(flashcardCount) +  '.ly', 'w') as file:
            file.write(lilypondVersion + '\n\\score {\n  \\new PianoStaff\n  <<\n    \\new Staff = "upper"  \\relative c\'\' { \\clef treble ' + f"{flashcardSides[0]}" + ' }\n    \\new Staff = "lower"  \\relative c { \\clef bass ' + f"{flashcardSides[1]}" + ' }\n  >>\n}\n')
        with open(temporaryFilesLocation + str(flashcardCount) + '.txt', "w") as f:
            f.write(flashcardSides[2].rstrip())

print('created ' + str(flashcardCount) + ' flashcards')

flashcardFiles = glob.glob(f"{temporaryFilesLocation}*.ly")
flashcardNames = []
for flashcardFile in flashcardFiles:
    flashcardNames.append(flashcardFile.split('.')[0].split('\\')[1])

targetTree = ET.parse(blankSVGFile)
targetRoot = targetTree.getroot()

pageHeight = 169.0094
pageWidth = 119.5016

horizontalCellCount = 1
gridWidth = pageWidth / 3
gridPosX = gridWidth
while gridPosX <= (pageWidth - 5): # buffer to prevent a line on the right edge
    ET.SubElement(targetRoot, 'path', { 'd': f"m {gridPosX},0 v {pageHeight} z", 'style': 'stroke-width: 0.5; stroke: #555555' })
    gridPosX += gridWidth
    horizontalCellCount += 1

verticalCellCount = 1
gridHeight = pageHeight / 6
gridPosY = gridHeight
while gridPosY <= (pageHeight - 5): # buffer to prevent a line on the bottom edge
    ET.SubElement(targetRoot, 'path', { 'd': f"m 0,{gridPosY} h {pageWidth} z", 'style': 'stroke-width: 0.5; stroke: #555555' })
    gridPosY += gridHeight
    verticalCellCount += 1

cellCount = horizontalCellCount * verticalCellCount
print("made " + str(cellCount) + " cells")

pageCount = 0
finishedFlashcardFrontSideCount = 0
flashcardPositionX = 0
flashcardPositionY = 0

for flashcard in flashcardNames:
    p = subprocess.run(f"{lilypondLocation} --svg {temporaryFilesLocation}{flashcard}.ly", shell=True, check=True, capture_output=True, encoding='utf-8')
    if p.returncode == 0:
        print(f"found {flashcard}")
        sourceTree = ET.parse(f"{flashcard}.svg")
        sourceRoot = sourceTree.getroot()
        numberOfElements = len(sourceRoot)
        
        targetGroup = ET.SubElement(targetRoot, 'g')
        targetGroup.set('transform', f"translate({flashcardPositionX},{flashcardPositionY})")
        
        c = 0
        for child in sourceRoot:
            childTag = child.tag.split('}')[1]
            # print(child.tag, type(child.tag), childTag)
            if (childTag == 'g' or childTag == 'a') and c <= (numberOfElements - 3): # exclude lilypond attribution
                targetGroup.append(child)
            c += 1

        finishedFlashcardFrontSideCount += 1
        if (finishedFlashcardFrontSideCount % horizontalCellCount) == 0:
            flashcardPositionX = 0
            flashcardPositionY += gridHeight
        else:
            flashcardPositionX += gridWidth
        
        # if (finishedFlashcardFrontSideCount % cellCount == 0):
        #     targetTree = ET.parse(blankSVGFile)
        #     targetRoot = targetTree.getroot()
        #     targetTree.write(f"front-page-{pageCount}.svg")
        #     pageCount += 1
    
    print(f'Command {p.args} exited with {p.returncode} code, output: \n{p.stdout}')

targetTree.write(f"front-page-{pageCount}.svg")



