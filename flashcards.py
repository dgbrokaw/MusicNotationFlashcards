import subprocess
import xml.etree.ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")

lilypondVersion = '\\version "2.24.4"'
lilypondLocation = 'c:\\Users\\dgbro\\lilypond-2.24.4\\bin\\lilypond'
filename = 'minimal-file'
p = subprocess.run(f"{lilypondLocation} --svg {filename}.ly", shell=True, check=True, capture_output=True, encoding='utf-8')

if p.returncode == 0:
    print(f"found {filename}")
    sourceTree = ET.parse(f"{filename}.svg")
    sourceRoot = sourceTree.getroot()
    targetTree = ET.parse("blank-page.svg")
    targetRoot = targetTree.getroot()
    numberOfElements = len(sourceRoot)
    
    pageHeight = 169.0094
    pageWidth = 119.5016
    gridWidth = pageWidth / 3
    gridPosX = gridWidth
    # vertical grid line 1
    ET.SubElement(targetRoot, 'path', { 'd': f"m {gridPosX},0 v {pageHeight} z", 'style': 'stroke-width: 0.5; stroke: #555555' })
    gridPosX += gridWidth
    # vertical grid line 2
    ET.SubElement(targetRoot, 'path', { 'd': f"m {gridPosX},0 v {pageHeight} z", 'style': 'stroke-width: 0.5; stroke: #555555' })

    gridHeight = pageHeight / 6
    gridPosY = gridHeight
    while gridPosY <= (pageHeight - 5): # buffer to prevent a line on the bottom edge
        ET.SubElement(targetRoot, 'path', { 'd': f"m 0,{gridPosY} h {pageWidth} z", 'style': 'stroke-width: 0.5; stroke: #555555' })
        gridPosY += gridHeight
    
    targetGroup = ET.SubElement(targetRoot, 'g')
    groupPositionX = 50
    # targetGroup.set('transform', f"translate({groupPositionX},0)")
    c = 0
    for child in sourceRoot:
        childTag = child.tag.split('}')[1]
        print(child.tag, type(child.tag), childTag)
        if (childTag == 'g' or childTag == 'a') and c <= (numberOfElements - 3): # exclude lilypond attribution
            targetGroup.append(child)
        c += 1
    targetTree.write('output.svg')

print(f'Command {p.args} exited with {p.returncode} code, output: \n{p.stdout}')

