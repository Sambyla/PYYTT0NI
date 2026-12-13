#Aloitus
    Hei. Tervetuloa hassuun tekoäly unicode merkkien putsaajaan. Pyrin tässä työssä käyttämään mahdollisimman paljon modulaarisuutta,jatkettavuutta sekä implementoiden input validaation käyttäjälle kaikissa inputeissa.

#Miten sitä käytetään?
    Käynnistetään aivan samoin tavoin kuin mikä vain python ohjelma, mutta pitää vain käynnistää main.py ohjelma. Muut osat ohjelma osaa löytää itse.
    Ohjelma pyrkii ohjeistamaan käyttäjää käytön ohessa aina eteenpäin.

#Huomioitavaa
    1. Ohjelma on tehty harjoituksena ja esimerkiksi erikoisessa input kentässä jota jouduin käyttämään unicoden hyväksymiseen käyttäjälle ei näy unikoodeja näytöllä testinsä kopioidessa. Ne on siellä, mutta näkymään ei ne renderöidy. Tämä todistautuu unicodetesting.py tiedostossa jonka käyttäjä voi itsekkin käydä kokemassa jätin sen tänne myös ihmeteltäväksi. 
    2. Ohjelma poistaa yleisimmin tekoälyn käyttämiä unikoodeja jotka kokosin listaan ohjelmalle. Ohjelma tällähetkellä poistaa vain ne.
    3. Ohjelman tiedosto osio toimii siten, että olemassa on kaksi tiedosto kansiota files kansion sisällä outputted ja readablefiles. Readablessa sisällä on kolme lormen .txt tiedostoa joihin on laitettu unikoodeja ohjelmalle poistettavaksi jos itse ei halua .txt tiedostoa värkätä, mutta ohjelma toimii itsekin syötetyillä.txt tiedostoilla kunhan ne laittaa readable kansioon. 

