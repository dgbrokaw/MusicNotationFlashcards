import glob
import xml.etree.ElementTree as ET
import subprocess

ET.register_namespace("", "http://www.w3.org/2000/svg")

lilypondVersion = '\\version "2.24.4"'
lilypondLocation = 'c:\\Users\\dgbro\\lilypond-2.24.4\\bin\\lilypond'
temporaryFilesLocation = 'intermediate\\'
blankSVGFile = 'blank-page.svg'

pageHeight = 169.0094
pageWidth = 119.5016
horizontalCellCount = 3
verticalCellCount = 6
gridWidth = pageWidth / horizontalCellCount
gridHeight = pageHeight / verticalCellCount
cellCount = horizontalCellCount * verticalCellCount
fontSize = str(169 / (verticalCellCount * 4.5)) + 'px'

flashcardCount = 0
flashcardAnswers = {}
with open('flashcards.txt', 'r') as flashcards:
    for line in flashcards:
        flashcardSides = line.split(':')
        with open(temporaryFilesLocation + str(flashcardCount) +  '.ly', 'w') as file:
            file.write(lilypondVersion + '\n\\score {\n  \\new PianoStaff\n  <<\n    \\new Staff = "upper"  \\relative c\'\' { \\clef treble ' + f"{flashcardSides[0]}" + ' }\n    \\new Staff = "lower"  \\relative c { \\clef bass ' + f"{flashcardSides[1]}" + ' }\n  >>\n}\n')
        flashcardAnswers[str(flashcardCount)] = flashcardSides[2].rstrip()
        flashcardCount += 1

print('creating ' + str(flashcardCount) + ' flashcards: ' + str(flashcardAnswers))

frontSideTree = ET.parse(blankSVGFile)
frontSideRoot = frontSideTree.getroot()
answerSideTree = ET.parse(blankSVGFile)
answerSideRoot = answerSideTree.getroot()

def addGridLinesToPage(pageRoot):
    gridPosX = gridWidth
    while gridPosX <= (pageWidth - 5): # buffer to prevent a line on the right edge
        ET.SubElement(pageRoot, 'path', { 'd': f"m {gridPosX},0 v {pageHeight} z", 'style': 'stroke-width: 0.5; stroke: #555555' })
        gridPosX += gridWidth
    gridPosY = gridHeight
    while gridPosY <= (pageHeight - 5): # buffer to prevent a line on the bottom edge
        ET.SubElement(pageRoot, 'path', { 'd': f"m 0,{gridPosY} h {pageWidth} z", 'style': 'stroke-width: 0.5; stroke: #555555' })
        gridPosY += gridHeight

addGridLinesToPage(frontSideRoot)

pageCount = 0
flashcardFrontPositionX = 0
flashcardAnswerPositionX = pageWidth - gridWidth
flashcardPositionY = 0

def writeFlashcardsFiles():
    frontSideTree.write(f"page-{pageCount}-front.svg")
    answerSideTree.write(f"page-{pageCount}-answers.svg")

i = 0
while i < flashcardCount: # names are zero-indexed
    flashcardName = str(i)
    p = subprocess.run(f"{lilypondLocation} --svg {temporaryFilesLocation}{flashcardName}.ly", shell=True, check=True, capture_output=True, encoding='utf-8')
    if p.returncode == 0:
        print(f"lilypond successfully created {flashcardName}.svg")
        lilypondOutputTree = ET.parse(f"{flashcardName}.svg")
        lilypondOutputRoot = lilypondOutputTree.getroot()
        
        frontSideGroup = ET.SubElement(frontSideRoot, 'g')
        frontSideGroup.set('transform', f"translate({flashcardFrontPositionX},{flashcardPositionY})")
        
        c = 0
        numberOfElements = len(lilypondOutputRoot)
        for child in lilypondOutputRoot:
            childTag = child.tag.split('}')[1]
            # print(child.tag, type(child.tag), childTag)
            if (childTag == 'g' or childTag == 'a') and c <= (numberOfElements - 3): # exclude lilypond attribution
                frontSideGroup.append(child)
            c += 1

        answerText = ET.SubElement(answerSideRoot, 'text', { 'text': flashcardAnswers.get(flashcardName), 'x': str(flashcardAnswerPositionX + gridWidth/2), 'y': str(flashcardPositionY + gridHeight/2), 'text-anchor': 'middle', 'style': f"font: {fontSize} sans-serif" })
        answerText.text = flashcardAnswers.get(flashcardName)

        i += 1
        if (i % horizontalCellCount) == 0:
            flashcardFrontPositionX = 0
            flashcardAnswerPositionX = pageWidth - gridWidth
            flashcardPositionY += gridHeight
        else:
            flashcardFrontPositionX += gridWidth
            flashcardAnswerPositionX -= gridWidth
        
        if (i % cellCount == 0):
            print(f"Page {pageCount} filled, creating a new page")
            writeFlashcardsFiles()
            frontSideTree = ET.parse(blankSVGFile)
            frontSideRoot = frontSideTree.getroot()
            addGridLinesToPage(frontSideRoot)
            answerSideTree = ET.parse(blankSVGFile)
            answerSideRoot = answerSideTree.getroot()
            pageCount += 1
            flashcardPositionY = 0
    # print(f'Command {p.args} exited with {p.returncode} code, output: \n{p.stdout}')

writeFlashcardsFiles()



