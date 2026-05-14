medida = float(input('Digite o valor em metros: '))
km = medida / 1000
hm = medida / 100
dam = medida / 10
dm = medida *  10
cm = medida * 100
mm = medida * 1000
print ('\n A medida de {}m. equivale a: \n\n {} Quilômetros(km). \n {} Hectômetros(hm). \n {} Decâmetros(dam).'
       ' \n {:.0f} Decímetros(dm). \n {:.0f} Centímetros(cm). \n {:.0f} Milímetros(mm).'.format(medida, km, hm, dam, dm, cm, mm))

input ()