class Solution:
    def replaceWords(self, dictionary: list[str], sentence: str) -> str:
        arr=sentence.split()
        dictionary.sort(key=len)
        for i in range(len(arr)):
            fl=arr[i]
            for j in range(len(dictionary)):
                if fl.startswith(dictionary[j]):
                    arr[i]=dictionary[j]
                    break
        return ' '.join(arr)