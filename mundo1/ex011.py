l = float(input('Qual a largura da parede: '))
h = float(input('Qual a altura da parede: '))
área = l * h
vol_tinta = área / 2
print(f'Sua parede tem a dimensão de {l}x{h} e sua é de {área}m².')
print(f'Para pintar essa parede, você precisará de {vol_tinta}L de tinta')
