# Ажил 4 — Синтетик өгөгдөл үүсгэх

**AI:** ChatGPT  
**Model:** GPT-6  
**Огноо:** 2026-12-19

## Prompt

Python програмын өгөгдлийн чанар шалгах туршилтад ашиглах 20 ширхэг бүрэн зохиомол хэрэглэгчийн өгөгдөл үүсгэ.

Шаардлага:

1. CSV форматтай байна.
2. Баганын нэр:
   - `user_id`
   - `full_name`
   - `email`
   - `age`
3. Нийт яг 20 хэрэглэгчийн мөр байна.
4. `user_id` давхцахгүй, хоосон биш байна.
5. `full_name` хоосон биш байна.
6. `email` хүчинтэй имэйл форматтай, давхцахгүй байна.
7. `age` нь 0-ээс их, 120-оос бага бүхэл тоо байна.
8. Бодит хүний хувийн мэдээлэл ашиглахгүй. Зөвхөн зохиомол нэр, имэйл үүсгэнэ.
9. CSV-ээс өөр тайлбар, Markdown хүснэгт, дугаарлалт оруулахгүй.
10. Хариултыг `users.csv` файлд шууд хадгалж болохоор гарга.

## AI-ийн хариулт


user_id,full_name,email,age
U001,Arden Veyra,arden.veyra@example.com,24
U002,Melina Frost,melina.frost@example.com,31
U003,Kairo Bennett,kairo.bennett@example.com,19
U004,Elara Quinn,elara.quinn@example.com,42
U005,Rowan Ellis,rowan.ellis@example.com,27
U006,Nova Sinclair,nova.sinclair@example.com,35
U007,Theo Marlow,theo.marlow@example.com,22
U008,Lyra Calloway,lyra.calloway@example.com,29
U009,Ezra Whitmore,ezra.whitmore@example.com,46
U010,Amara Winslow,amara.winslow@example.com,38
U011,Silas Everly,silas.everly@example.com,55
U012,Freya Hollis,freya.hollis@example.com,21
U013,Orion Blake,orion.blake@example.com,33
U014,Selene Archer,selene.archer@example.com,28
U015,Dorian Wells,dorian.wells@example.com,61
U016,Isla Monroe,isla.monroe@example.com,25
U017,Cassian Reed,cassian.reed@example.com,44
U018,Thea Sterling,thea.sterling@example.com,36
U019,Lucian Hayes,lucian.hayes@example.com,18
U020,Anya Roswell,anya.roswell@example.com,50
