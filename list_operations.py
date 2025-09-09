def flatten_list(nested_list):
    """
    İç içe geçmiş bir listeyi düzleştirir.
    Örnek: [[1, 'a', ['cat'], 2], [[[3]], 'dog'], 4, 5] -> [1, 'a', 'cat', 2, 3, 'dog', 4, 5]
    """
    flattened = []
    for item in nested_list:
        if isinstance(item, list):
            flattened.extend(flatten_list(item))
        else:
            flattened.append(item)
    return flattened

def reverse_nested_list(nested_list):
    """
    İç içe geçmiş bir listenin elemanlarını ve alt listelerin elemanlarını tersine çevirir.
    Örnek: [[1, 2], [3, 4], [5, 6, 7]] -> [[[7, 6, 5], [4, 3], [2, 1]]]
    """
    # Ana listeyi tersine çevir
    nested_list.reverse()
    
    # Her bir alt listeyi kontrol et ve tersine çevir
    for i in range(len(nested_list)):
        if isinstance(nested_list[i], list):
            reverse_nested_list(nested_list[i]) # Özyinelemeli çağrı
            
    return nested_list

if __name__ == "__main__":
    # flatten_list fonksiyonu için testler
    print("--- flatten_list Testleri ---")
    input_flat_1 = [[1,'a',['cat'],2],[[[3]],'dog'],4,5]
    output_flat_1 = flatten_list(input_flat_1)
    print(f"Giriş: {input_flat_1}")
    print(f"Çıkış: {output_flat_1}")
    print("-" * 30)

    input_flat_2 = [1, [2, [3, 4]], 5]
    output_flat_2 = flatten_list(input_flat_2)
    print(f"Giriş: {input_flat_2}")
    print(f"Çıkış: {output_flat_2}")
    print("-" * 30)

    # reverse_nested_list fonksiyonu için testler
    print("\n--- reverse_nested_list Testleri ---")
    input_reverse_1 = [[1, 2], [3, 4], [5, 6, 7]]
    # Fonksiyon listeyi doğrudan değiştirdiği için kopyasını gönderiyoruz
    output_reverse_1 = reverse_nested_list([list(item) if isinstance(item, list) else item for item in input_reverse_1])
    print(f"Giriş: {input_reverse_1}")
    print(f"Çıkış: {output_reverse_1}")
    print("-" * 30)

    input_reverse_2 = [[1], [2, 3], [4, [5, 6]]]
    output_reverse_2 = reverse_nested_list([list(item) if isinstance(item, list) else item for item in input_reverse_2])
    print(f"Giriş: {input_reverse_2}")
    print(f"Çıkış: {output_reverse_2}")
    print("-" * 30)
