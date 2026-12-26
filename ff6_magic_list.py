"""
FF6のROMがないと実行できない
日本版のROMのアドレスにしているので海外版とかだとおそらくずれる
"""

from ff6_structures import Elements,StatusEffect,MagicStatus,MagicList
import json

class Magic:
    def __init__(self,address,chunk,index) -> None:
        self.adddress=address
        self.index=index
        self.name=MagicList[self.index]

        self.scope=chunk[0]
        self.element=Elements(chunk[1])
        self.attack_type=MagicStatus(chunk[2] | chunk[3]<<8 | chunk[4]<<16 )
        self.mp=chunk[5]
        self.effect_point=chunk[6]
        self.message=chunk[7]
        self.accuracy=chunk[8]
        self.special=chunk[9]
        self.status_effect=StatusEffect(chunk[10]<<24 | chunk[11]<<16 | chunk[12]<<8 | chunk[13] )
    def __str__(self) -> str:
        return f"[{hex(self.index)}] Name={self.name},MP={self.mp},EP={self.effect_point},AC={self.accuracy},mes={self.attack_type}"
    def to_dict(self):
        return {
            "ff6_rom_address": hex(self.adddress),
            "index": self.index,
            "index_hex": hex(self.index),
            "name": self.name,
            "scope": self.scope,
            "element": list(self.element),
            "attack_type": list(self.attack_type),
            "mp": self.mp,
            "effect_point": self.effect_point,
            "message": self.message,
            "accuracy": self.accuracy,
            "special": self.special,
            "status_effect": list(self.status_effect)
        }


def read_ranges_from_file(file_path, start_address, end_address, chunk_size):
    with open(file_path, 'rb') as file:
        index=0
        magics = []
        for offset in range(start_address, end_address, chunk_size):
            file.seek(offset)
            chunk = file.read(chunk_size)
            mag=Magic(offset,chunk,index)
            magics.append( mag.to_dict() )
            print(mag.to_dict())
            index+=1
        with open("ff6_magics.json","w",encoding="utf-8") as wf:
            wf.write( json.dumps(magics,indent=4,ensure_ascii=False) )

def main():
    file_path = 'ff6.sfc' #ROMのパス
    start_address = 0x046AC0       # 読み込み開始アドレス
    end_address = 0x0478BF         # 読み込み終了アドレス
    chunk_size = 14  # 魔法のデータサイズ（14バイト）

    read_ranges_from_file(file_path, start_address, end_address, chunk_size)

main()