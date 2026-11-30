from django.contrib import admin, messages
from django.contrib.auth.admin import UserAdmin

from OffreApp.models import Vehicule

from .models import Entreprise, Utilisateur


# Register your models here.
class UtilisateurAdmin(UserAdmin):
    exclude = ("user_id",)
    add_fieldsets = (
        (
            None,
            {
                "classes": ("wide",),
                "fields": (
                    "username",
                    "email",
                    "role",
                    "telephone",
                    "password1",
                    "password2",
                ),
            },
        ),
    )
    fieldsets = UserAdmin.fieldsets + (
        ("Infos supplémentaires", {"fields": ("role", "telephone")}),
    )

    list_display = (
        "user_id",
        "username",
        "first_name",
        "last_name",
        "role",
        "email",
        "is_active",
    )
    ordering = ("-user_id",)
    list_filter = ("role", "is_active", "is_staff")
    search_fields = ("username",)
    list_per_page = 2
    list_editable = ("role", "username")

    actions = ("activer_utilisateur", "desactiver_utilisateur")

    @admin.action(description="Activer les utilisateurs sélectionnés")
    def activer_utilisateur(self, request, queryset):
        nb = queryset.update(is_active=True)
        self.message_user(
            request, f"{nb} utilisateur(s) activé(s) avec succès", messages.SUCCESS
        )

    @admin.action(description="Desactiver les utilisateurs sélectionnés")
    def desactiver_utilisateur(self, request, queryset):
        if queryset.filter(pk=request.user.pk).exists():
            self.message_user(
                request, "Vous ne pouvez pas désactiver votre compte", messages.WARNING
            )
            queryset = queryset.exclude(pk=request.user.pk)
        nb = queryset.update(is_active=False)
        self.message_user(
            request, f"{nb} utilisateur(s) desactivé(s) avec succès", messages.SUCCESS
        )


class VehiculeInline(admin.StackedInline):
    model = Vehicule
    fields = ("matricule", "typevehicule", "capacite_Kg", "disponible")
    extra = 1
    show_change_link = True


@admin.register(Entreprise)
class EntrepriseAdmin(admin.ModelAdmin):
    list_display = ("raison_sociale", "matricule_fiscale", "type_entreprise", "gerant")
    search_fields = ("raison_sociale", "gerant__username")
    readonly_fields = ("created_at", "updated_at")
    list_filter = ("type_entreprise",)

    inlines = (VehiculeInline,)


admin.site.register(Utilisateur, UtilisateurAdmin)
# admin.site.register(Entreprise)
