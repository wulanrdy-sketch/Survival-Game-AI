# Survival Island - Intelligent NPC
# Empat algoritma decision-making tanpa library khusus
import random


def buat_npc():
    return dict(health=100, hunger=50, energy=80, enemy_distance=10, food=3, resources=0)


def makanan(n):
    return 'Makan' if n['food'] > 0 else 'Mencari makanan'


def decision_tree(n):
    if n['enemy_distance'] <= 5:
        if n['health'] <= 30 or n['energy'] <= 20:
            return 'Melarikan diri'
        return 'Menyerang'
    elif n['hunger'] >= 70:
        return makanan(n)
    elif n['energy'] <= 30:
        return 'Beristirahat'
    return 'Mengumpulkan sumber daya'


def selector(*nodes):
    for node in nodes:
        hasil = node()
        if hasil is not None:
            return hasil
    return None


def sequence(*nodes):
    hasil = None
    for node in nodes:
        hasil = node()
        if hasil is None:
            return None
    return hasil


def kondisi(nilai):
    return True if nilai else None


def behaviour_tree(n):
    return selector(
        lambda: sequence(lambda: kondisi(n['enemy_distance'] <= 5),
                         lambda: kondisi(n['health'] <= 40 or n['energy'] <= 25),
                         lambda: 'Melarikan diri'),
        lambda: sequence(lambda: kondisi(n['enemy_distance'] <= 5), lambda: 'Menyerang'),
        lambda: sequence(lambda: kondisi(n['energy'] <= 30), lambda: 'Beristirahat'),
        lambda: sequence(lambda: kondisi(n['hunger'] >= 60), lambda: makanan(n)),
        lambda: 'Mengumpulkan sumber daya')


def fuzzy_tinggi(x, a, b):
    return max(0.0, min(1.0, (x-a)/(b-a)))


def fuzzy_logic(n):
    lapar = fuzzy_tinggi(n['hunger'], 40, 80)
    lelah = 1-fuzzy_tinggi(n['energy'], 20, 60)
    lemah = 1-fuzzy_tinggi(n['health'], 30, 70)
    dekat = 1-fuzzy_tinggi(n['enemy_distance'], 2, 10)
    skor = {'Melarikan diri': min(dekat, max(lemah, lelah)),
            'Menyerang': min(dekat, 1-lemah, 1-lelah),
            makanan(n): min(lapar, 1-dekat),
            'Beristirahat': min(lelah, 1-dekat),
            'Mengumpulkan sumber daya': min(1-lapar, 1-lelah, 1-dekat)}
    return max(skor, key=skor.get)


def markov_system(n, sebelumnya, rng=random):
    # Probabilitas transisi dikondisikan pada keadaan NPC saat ini.
    transisi = {'Mengumpulkan sumber daya': [20,20,60],
                'Mencari makanan': [50,20,30], 'Makan': [10,40,50],
                'Beristirahat': [20,10,70], 'Menyerang': [20,60,20],
                'Melarikan diri': [20,60,20]}
    if n['enemy_distance'] <= 5:
        p = 0.8 if n['health'] <= 40 or n['energy'] <= 25 else 0.2
        return 'Melarikan diri' if rng.random() < p else 'Menyerang'
    bobot = transisi.get(sebelumnya, [30,30,40]).copy()
    if n['hunger'] >= 70:
        bobot[0] *= 4
    if n['energy'] <= 30:
        bobot[1] *= 4
    aksi = [makanan(n), 'Beristirahat', 'Mengumpulkan sumber daya']
    angka = rng.random() * sum(bobot)
    kumulatif = 0
    for pilihan, nilai in zip(aksi, bobot):
        kumulatif += nilai
        if angka < kumulatif:
            return pilihan
    return aksi[-1]


def update_npc(n, aksi):
    n['hunger'] += 5
    if aksi == 'Menyerang':
        n['health'] -= 15
        n['energy'] -= 20
        n['enemy_distance'] = 15
    elif aksi == 'Melarikan diri':
        n['energy'] -= 10
        n['enemy_distance'] = 20
    elif aksi == 'Makan' and n['food'] > 0:
        n['hunger'] -= 40
        n['food'] -= 1
    elif aksi == 'Mencari makanan':
        n['food'] += 2
        n['energy'] -= 10
    elif aksi == 'Beristirahat':
        n['energy'] += 30
        n['health'] += 5
    elif aksi == 'Mengumpulkan sumber daya':
        n['resources'] += 2
        n['energy'] -= 10
    if n['hunger'] >= 90:
        n['health'] -= 10
    if n['energy'] <= 0:
        n['health'] -= 5
    for k in ('health', 'hunger', 'energy'):
        n[k] = max(0, min(100, n[k]))
    return n


METODE = {'1': 'Decision Tree', '2': 'Behaviour Tree', '3': 'Fuzzy Logic', '4': 'Markov Systems'}


def keputusan(pilihan, n, sebelumnya, rng):
    if pilihan == '4':
        return markov_system(n, sebelumnya, rng)
    return {'1': decision_tree, '2': behaviour_tree, '3': fuzzy_logic}[pilihan](n)


def simulasi(pilihan, seed=42):
    n = buat_npc()
    sebelumnya = 'Mengumpulkan sumber daya'
    lingkungan = random.Random(seed)
    rng = random.Random(seed+1)
    print('\nAlgoritma:', METODE[pilihan])
    for ronde in range(1, 21):
        n['enemy_distance'] = lingkungan.randint(1, 20)
        print(f'\nRonde {ronde}: {n}')
        aksi = keputusan(pilihan, n, sebelumnya, rng)
        update_npc(n, aksi)
        print('Keputusan:', aksi, '| Setelah:', n)
        sebelumnya = aksi
        if n['health'] <= 0:
            print('GAME OVER')
            break
    else:
        print('NPC bertahan selama 20 ronde!')
    return n


def pengujian():
    skenario = [dict(health=20, enemy_distance=3),
                dict(hunger=85, food=0, enemy_distance=15),
                dict(energy=15, hunger=40, enemy_distance=20),
                dict(hunger=20, energy=90, enemy_distance=20)]
    rng = random.Random(42)
    for i, atribut in enumerate(skenario, 1):
        n = buat_npc()
        n.update(atribut)
        print(f'\nSkenario {i}: {n}')
        for p, nama in METODE.items():
            print(nama, ':', keputusan(p, n, 'Mengumpulkan sumber daya', rng))


def main():
    print('SURVIVAL ISLAND - INTELLIGENT NPC')
    for p, nama in METODE.items():
        print(p + '.', nama)
    print('5. Pengujian empat algoritma')
    pilihan = input('Pilih menu (1-5): ').strip()
    if pilihan in METODE:
        simulasi(pilihan)
    elif pilihan == '5':
        pengujian()
    else:
        print('Pilihan tidak valid.')


if __name__ == '__main__':
    main()
