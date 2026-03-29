-- MySQL Workbench Forward Engineering

SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0;
SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0;
SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION';

-- -----------------------------------------------------
-- Schema estafadores_pag
-- -----------------------------------------------------

-- -----------------------------------------------------
-- Schema estafadores_pag
-- -----------------------------------------------------
CREATE SCHEMA IF NOT EXISTS `estafadores_pag` DEFAULT CHARACTER SET utf8 ;
USE `estafadores_pag` ;

-- -----------------------------------------------------
-- Table `estafadores_pag`.`user`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `estafadores_pag`.`user` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `first_name` VARCHAR(45) NULL,
  `last_name` VARCHAR(45) NULL,
  `email` VARCHAR(200) NULL,
  `password` VARCHAR(255) NULL,
  `rut` VARCHAR(45) NULL,
  `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `status` ENUM('active', 'inactive') NULL,
  PRIMARY KEY (`id`))
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `estafadores_pag`.`person`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `estafadores_pag`.`person` (
  `id` INT NOT NULL AUTO_INCREMENT,
  `firtst_name_person` VARCHAR(45) NULL,
  `last_name_person` VARCHAR(45) NULL,
  `rut` VARCHAR(45) NULL,
  `company_name` VARCHAR(45) NULL,
  `rut_company` VARCHAR(45) NULL,
  `description` VARCHAR(255) NULL,
  `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `user_id` INT NOT NULL,
  PRIMARY KEY (`id`, `user_id`),
  INDEX `fk_person_user_idx` (`user_id` ASC) VISIBLE,
  CONSTRAINT `fk_person_user`
    FOREIGN KEY (`user_id`)
    REFERENCES `estafadores_pag`.`user` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `estafadores_pag`.`alter_document`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `estafadores_pag`.`alter_document` (
  `id` INT NOT NULL,
  `name` VARCHAR(255) NULL,
  `file_type` MEDIUMBLOB NULL,
  `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `person_id` INT NOT NULL,
  PRIMARY KEY (`id`, `person_id`),
  INDEX `fk_alter_person1_idx` (`person_id` ASC) VISIBLE,
  CONSTRAINT `fk_alter_person1`
    FOREIGN KEY (`person_id`)
    REFERENCES `estafadores_pag`.`person` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


-- -----------------------------------------------------
-- Table `estafadores_pag`.`alter_photo`
-- -----------------------------------------------------
CREATE TABLE IF NOT EXISTS `estafadores_pag`.`alter_photo` (
  `id` INT NOT NULL,
  `name` VARCHAR(255) NULL,
  `file_type` MEDIUMBLOB NULL,
  `created_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP,
  `updated_at` DATETIME NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
  `person_id` INT NOT NULL,
  PRIMARY KEY (`id`, `person_id`),
  INDEX `fk_alter_person1_idx` (`person_id` ASC) VISIBLE,
  CONSTRAINT `fk_alter_person10`
    FOREIGN KEY (`person_id`)
    REFERENCES `estafadores_pag`.`person` (`id`)
    ON DELETE NO ACTION
    ON UPDATE NO ACTION)
ENGINE = InnoDB;


SET SQL_MODE=@OLD_SQL_MODE;
SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS;
SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS;
