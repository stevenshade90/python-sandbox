class Dog:

    #Constructor
    def __init__(self, name, age):
        self.DogName = name
        self.DogAge = age

        self.VetInfo = { 'location' : 'williamsport',
                         'billing type' : 'auto deduction' }
    
    #Methods
    def DisplayDogInfo(self):
        print(f'Dog\'s name is {self.DogName} and is {self.DogAge} years old')


    def RollOver(self):
        print(f'{self.DogName} is rolling over!')


    def BellyRub(self):
        print(f'{self.DogName} is getting a belly rub at {self.DogAge} age!')


    def VetProtectionSelection(self):

        protectionNotSelected = True
        while protectionNotSelected:

            self.protection_plan = input('Select your protection plan - [G, S, B]: ')

            if self.protection_plan.lower() == 'g':
                self.VetInfo['protection type'] = 'gold'
                print('You selected gold')
                protectionNotSelected=False

            elif self.protection_plan.lower() == 's':
                self.VetInfo['protection type'] = 'silver'
                print('You selected silver')
                protectionNotSelected=False


            elif self.protection_plan.lower() == 'b':
                self.VetInfo['protection type'] = 'bronze'
                print('You selected bronze')
                protectionNotSelected=False

            else:
                print('Invalid selection')
        
        #Display vet info??
        self.display_info_selection = input('Display vet info? (Y/N): ')

        if self.display_info_selection.lower() == 'y':
            self.DisplayVetInfo()


    def DisplayVetInfo(self):
        i = 1
        print('\nHere is your vet information:')
        for key, value in self.VetInfo.items():
            print(f'   {i}. {key} : {value}')
            i+=1


dog1 = Dog('Jimbo', 2)
dog1.RollOver()
dog1.BellyRub()
dog1.VetProtectionSelection()