l = float(input('Qual a largura da parede: '))
h = float(input('Qual a altura da parede: '))
área = l * h
vol_tinta = area / 2
print('Sua parede tem a dimensão de {}x{} e sua é de {}m².'.format(l,h,area))
print('Para pintar essa parede, você precisará de {}L de tinta'.format(vol_tinta))
