import heapq



class Node:
    def __init__(self, char: str, frequency: int):
        self.char = char
        self.frequency = frequency
        self.left = None
        self.right = None

    def __lt__(self, other):
        return self.frequency < other.frequency

def generateCode(node: Node, codeMap: dict, codeStr = ''):
    if node is None: 
        return
    
    if node.char is not None:
        codeMap[node.char] = codeStr or "0"
        return
    
    generateCode(node=node.left, codeMap=codeMap, codeStr=codeStr+"0")
    generateCode(node=node.right, codeMap=codeMap, codeStr=codeStr+"1")


def huffmanEncode(text:str):
    codeMap = {}
    frequencyMap = {}
    node = []

    for char in text:
        frequencyMap[char] = frequencyMap.get(char, 0) + 1

    node = [Node(char=key, frequency=val) for key, val in frequencyMap.items()]
    heapq.heapify(node)

    while(len(node) > 1):
        left = heapq.heappop(node)
        right = heapq.heappop(node)

        zNode = Node(char=None, frequency=left.frequency + right.frequency)
        zNode.left = left
        zNode.right = right

        heapq.heappush(node, zNode)

    root = node[0]
    generateCode(node=root, codeMap=codeMap)

    encodedStr = "".join(codeMap[char] for char in text)

    # print("frequency map: ",frequencyMap)
    # print("code map",codeMap)
    # print("encoded: ",encodedStr)

    return root, encodedStr



def huffmanDecode(encodedStr: str, node: Node):
    decoded = []
    current = node

    for bit in encodedStr:
        if bit == "0":
            current = current.left
        else:
            current = current.right

        if current.char is not None:
            decoded.append(current.char)
            current = node

    decodedStr = "".join(char for char in decoded)
    return decodedStr


tree, encoded = huffmanEncode("Hello world :)")
print(encoded)

decoded = huffmanDecode(encodedStr=encoded,  node=tree)

print("decoded: ", decoded)