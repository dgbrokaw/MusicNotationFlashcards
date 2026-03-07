import subprocess
import xml.etree.ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")

lilypondLocation = 'c:\\Users\\dgbro\\lilypond-2.24.4\\bin\\lilypond'
filename = 'minimal-file'
p = subprocess.run(f"{lilypondLocation} --svg {filename}.ly", shell=True, check=True, capture_output=True, encoding='utf-8')

if p.returncode == 0:
    print(f"found {filename}")
    sourceTree = ET.parse(f"{filename}.svg")
    sourceRoot = sourceTree.getroot()
    targetTree = ET.parse("blank-page.svg")
    targetRoot = targetTree.getroot()
    print(sourceRoot.tag)
    numberOfElements = len(sourceRoot)
    targetGroup = ET.SubElement(targetRoot, 'g')
    c = 0
    for child in sourceRoot:
        childTag = child.tag.split('}')[1]
        print(child.tag, type(child.tag), childTag)
        if (childTag == 'g' or childTag == 'a') and c <= (numberOfElements - 3): # exclude lilypond attribution
            targetGroup.append(child)
        c += 1
    targetTree.write('output.svg')

# 'p' is instance of 'CompletedProcess(args='ls -la', returncode=0)'
print(f'Command {p.args} exited with {p.returncode} code, output: \n{p.stdout}')
# Command ls -la exited with 0 code

